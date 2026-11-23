#!/usr/bin/env python3
"""Compare two recorded UI scenario runs and report affected wiki pages."""

import argparse
import json
from pathlib import Path
import re


CONTEXT_FIELDS = ('platform', 'locale', 'theme', 'display_scale', 'window_size', 'fixture')
STEP_ID = re.compile(r'[a-z][a-z0-9-]*')


def read_json(path):
    with path.open(encoding='utf-8') as stream:
        result = json.load(stream)
    if not isinstance(result, dict):
        raise ValueError(f'{path} must contain an object')
    return result


def load_run(folder, scenario, step_ids):
    path = folder / 'run.json'
    run = read_json(path)
    if (run.get('scenario'), run.get('revision')) != (scenario['id'], scenario['revision']):
        raise ValueError(f'{path} belongs to a different scenario revision')
    if not isinstance(run.get('build'), str) or not run['build'].strip():
        raise ValueError(f'{path} requires a build identifier')
    context = run.get('context')
    if not isinstance(context, dict) or any(
            not isinstance(context.get(field), str) or not context[field].strip() for field in CONTEXT_FIELDS):
        raise ValueError(f'{path} requires capture context: {", ".join(CONTEXT_FIELDS)}')
    if 'fixture' in scenario and context['fixture'] != scenario['fixture']:
        raise ValueError(f'{path} does not use the scenario fixture {scenario["fixture"]}')
    steps = run.get('steps')
    if not isinstance(steps, dict) or set(steps) - step_ids:
        raise ValueError(f'{path} has invalid step IDs')
    for step_id, result in steps.items():
        if (not isinstance(result, dict) or result.get('status') not in ('pass', 'fail', 'blocked')
                or not isinstance(result.get('evidence'), str) or not result['evidence'].strip()):
            raise ValueError(f'{path}: {step_id} requires pass/fail/blocked and evidence')
    return run


def read_png(path):
    from PIL import Image

    with Image.open(path) as image:
        if image.format != 'PNG' or getattr(image, 'is_animated', False):
            raise ValueError(f'{path} must be a single-frame PNG')
        return image.convert('RGBA')


def compare_images(reference, current, difference_path):
    from PIL import Image, ImageChops

    if reference.size != current.size:
        return {'status': 'size-changed', 'reference_size': reference.size, 'current_size': current.size}
    channels = ImageChops.difference(reference, current).split()
    largest_delta = channels[0]
    for channel in channels[1:]:
        largest_delta = ImageChops.lighter(largest_delta, channel)
    unchanged = largest_delta.histogram()[0]
    total = current.width * current.height
    changed = total - unchanged
    if not changed:
        return {'status': 'identical', 'changed_pixels': 0}

    mask = largest_delta.point(lambda value: 255 if value else 0)
    dimmed = Image.blend(current.convert('RGB'), Image.new('RGB', current.size), 0.55)
    Image.composite(Image.new('RGB', current.size, 'red'), dimmed, mask).save(difference_path)
    return {
        'status': 'pixels-changed', 'changed_pixels': changed,
        'changed_percent': 100 * changed / total, 'bounds': mask.getbbox(),
        'difference': difference_path.name,
    }


def compare(scenario_path, baseline_dir, candidate_dir, output):
    scenario = read_json(scenario_path)
    if (not isinstance(scenario.get('id'), str) or not STEP_ID.fullmatch(scenario['id'])
            or type(scenario.get('revision')) is not int or scenario['revision'] < 1):
        raise ValueError('Scenario requires an id and a positive integer revision')
    steps = scenario.get('steps')
    if not isinstance(steps, list) or not steps:
        raise ValueError('Scenario requires at least one step')
    step_ids = set()
    for step in steps:
        step_id = step.get('id') if isinstance(step, dict) else None
        if not isinstance(step_id, str) or not STEP_ID.fullmatch(step_id) or step_id in step_ids:
            raise ValueError(f'Invalid or duplicate scenario step ID: {step_id}')
        step_ids.add(step_id)

    baseline = load_run(baseline_dir, scenario, step_ids)
    candidate = load_run(candidate_dir, scenario, step_ids)
    if any(baseline['steps'].get(step_id, {}).get('status') != 'pass' for step_id in step_ids):
        raise ValueError('Baseline must have passed every step')
    context_changes = {
        key: [baseline['context'].get(key), candidate['context'].get(key)]
        for key in sorted(baseline['context'].keys() | candidate['context'].keys())
        if baseline['context'].get(key) != candidate['context'].get(key)
    }
    # Every run has a fresh report directory, so artifacts cannot be mistaken for an earlier run.
    output.mkdir(parents=True)
    results = []
    for step in steps:
        step_id = step['id']
        observed = candidate['steps'].get(step_id)
        result = {'step': step_id, 'documentation': step.get('documentation', []), 'observed': observed}
        if observed is None or observed['status'] == 'blocked':
            result['status'] = 'incomplete'
        elif observed['status'] == 'fail':
            result['status'] = 'assertion-failed'
        elif not step.get('capture'):
            result['status'] = 'passed'
        elif context_changes:
            result['status'] = 'context-changed'
        else:
            reference_path = baseline_dir / f'{step_id}.png'
            current_path = candidate_dir / f'{step_id}.png'
            try:
                result.update(compare_images(read_png(reference_path), read_png(current_path),
                                             output / f'{step_id}-diff.png'))
            except (OSError, ValueError) as error:
                result.update(status='incomplete', detail=str(error))
        results.append(result)

    statuses = {result['status'] for result in results}
    if statuses & {'incomplete', 'context-changed'}:
        exit_code = 2
    elif statuses & {'assertion-failed', 'pixels-changed', 'size-changed'}:
        exit_code = 1
    else:
        exit_code = 0
    report = {
        'scenario': scenario['id'], 'revision': scenario['revision'], 'reference_build': baseline['build'],
        'current_build': candidate['build'], 'context_changes': context_changes,
        'steps': results, 'exit_code': exit_code,
    }
    report_path = output / 'report.json'
    report_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    print(report_path)
    return exit_code


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('scenario', type=Path)
    parser.add_argument('baseline', type=Path)
    parser.add_argument('candidate', type=Path)
    parser.add_argument('--out', type=Path, required=True, help='new directory for the report and pixel differences')
    args = parser.parse_args()
    try:
        from PIL import Image  # Check the optional dependency before creating any report artifacts.
    except ImportError:
        parser.exit(2, 'Screenshot comparison requires Pillow in the active Python environment.\n')
    try:
        return compare(args.scenario, args.baseline, args.candidate, args.out)
    except (OSError, ValueError, Image.DecompressionBombError) as error:
        parser.exit(2, f'{error}\n')


if __name__ == '__main__':
    raise SystemExit(main())
