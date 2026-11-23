/* Source-only catalogue using the JDK parser. No GAMA classes are loaded. */
import com.sun.source.tree.*;
import com.sun.source.util.*;
import javax.tools.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.security.MessageDigest;
import java.util.*;

public class PreferencesFromSource {
    record Definition(ExpressionTree value, String scope) {}
    final Map<String, Definition> constants = new HashMap<>();
    final List<String> warnings = new ArrayList<>();

    String value(ExpressionTree expression, String scope, Set<String> seen) {
        if (expression instanceof LiteralTree literal &&
                (literal.getValue() instanceof String || literal.getValue() instanceof Boolean))
            return String.valueOf(literal.getValue());
        if (expression instanceof ParenthesizedTree paren) return value(paren.getExpression(), scope, seen);
        if (expression instanceof BinaryTree binary && binary.getKind() == Tree.Kind.PLUS) {
            return value(binary.getLeftOperand(), scope, new HashSet<>(seen))
                    + value(binary.getRightOperand(), scope, new HashSet<>(seen));
        }
        if (expression instanceof IdentifierTree || expression instanceof MemberSelectTree) {
            String name = expression.toString();
            for (String context = scope; ; ) {
                String key = context.isEmpty() ? name : context + "." + name;
                Definition definition = constants.get(key);
                if (definition != null) {
                    if (!seen.add(key)) throw new IllegalArgumentException("cyclic constant " + key);
                    return value(definition.value(), definition.scope(), seen);
                }
                int dot = context.lastIndexOf('.');
                if (context.isEmpty()) break;
                context = dot < 0 ? "" : context.substring(0, dot);
            }
        }
        throw new IllegalArgumentException("unresolved expression: " + expression);
    }

    String resolve(ExpressionTree expression, String scope, String field) {
        try { return value(expression, scope, new HashSet<>()); }
        catch (IllegalArgumentException error) {
            warnings.add(field + ": " + error.getMessage());
            return "UNRESOLVED(" + expression + ")";
        }
    }

    static List<MethodInvocationTree> chain(ExpressionTree expression) {
        if (expression instanceof ParenthesizedTree paren) return chain(paren.getExpression());
        if (expression instanceof TypeCastTree cast) return chain(cast.getExpression());
        var calls = new ArrayList<MethodInvocationTree>();
        if (expression instanceof MethodInvocationTree call) {
            if (call.getMethodSelect() instanceof MemberSelectTree select) calls.addAll(chain(select.getExpression()));
            calls.add(call);
        }
        return calls;
    }

    static String method(MethodInvocationTree call) {
        return call.getMethodSelect() instanceof MemberSelectTree select
                ? select.getIdentifier().toString() : call.getMethodSelect().toString();
    }

    static String escape(String value) {
        StringBuilder out = new StringBuilder("\"");
        for (char c : value.toCharArray()) {
            switch (c) {
                case '"' -> out.append("\\\"");
                case '\\' -> out.append("\\\\");
                case '\n' -> out.append("\\n");
                case '\r' -> out.append("\\r");
                case '\t' -> out.append("\\t");
                default -> { if (c < 32) out.append(String.format("\\u%04x", (int)c)); else out.append(c); }
            }
        }
        return out.append('"').toString();
    }

    static String object(Map<String, String> row) {
        var parts = new ArrayList<String>();
        row.forEach((key, value) -> parts.add(escape(key) + ": " + escape(value)));
        return "{" + String.join(", ", parts) + "}";
    }

    void run(Path source, Path output) throws Exception {
        JavaCompiler compiler = ToolProvider.getSystemJavaCompiler();
        if (compiler == null) throw new IllegalArgumentException("A full JDK is required, not a JRE");
        var diagnostics = new DiagnosticCollector<JavaFileObject>();
        var rows = new ArrayList<Map<String, String>>();
        try (var manager = compiler.getStandardFileManager(diagnostics, Locale.ROOT, StandardCharsets.UTF_8)) {
            JavacTask task = (JavacTask)compiler.getTask(null, manager, diagnostics,
                    List.of("-proc:none"), null, manager.getJavaFileObjects(source.toFile()));
            var units = new ArrayList<CompilationUnitTree>();
            task.parse().forEach(units::add); // Deliberately no analyze/execute: dependencies are not needed.
            for (var diagnostic : diagnostics.getDiagnostics()) {
                if (diagnostic.getKind() == Diagnostic.Kind.ERROR)
                    throw new IllegalArgumentException("Java parse error at line " + diagnostic.getLineNumber() + ": " + diagnostic.getMessage(Locale.ROOT));
            }
            var positions = Trees.instance(task).getSourcePositions();
            // Collect class fields first: forward references and repeated NAME constants retain their scope.
            for (var unit : units) new TreeScanner<Void, String>() {
                @Override public Void visitClass(ClassTree node, String parent) {
                    String scope = parent.isEmpty() ? node.getSimpleName().toString() : parent + "." + node.getSimpleName();
                    for (Tree member : node.getMembers()) {
                        if (member instanceof VariableTree field && field.getInitializer() != null)
                            constants.put(scope + "." + field.getName(), new Definition(field.getInitializer(), scope));
                        if (member instanceof ClassTree nested) scan(nested, scope);
                    }
                    return null;
                }
            }.scan(unit, "");
            for (var unit : units) new TreeScanner<Void, String>() {
                @Override public Void visitClass(ClassTree node, String parent) {
                    String scope = parent.isEmpty() ? node.getSimpleName().toString() : parent + "." + node.getSimpleName();
                    for (Tree member : node.getMembers()) {
                        if (member instanceof ClassTree nested) scan(nested, scope);
                        if (!(member instanceof VariableTree field) || field.getInitializer() == null) continue;
                        var calls = chain(field.getInitializer());
                        if (calls.isEmpty() || !method(calls.get(0)).equals("create")) continue;
                        if (!field.getType().toString().matches("(?:[\\w.]+\\.)?Pref(?:<.*>)?")) continue;
                        var create = calls.get(0).getArguments();
                        if (create.size() != 5) {
                            warnings.add(scope + "." + field.getName() + ": unsupported create arity " + create.size());
                            continue;
                        }
                        String name = scope + "." + field.getName();
                        var row = new LinkedHashMap<String, String>();
                        row.put("field", name);
                        row.put("line", String.valueOf(unit.getLineMap().getLineNumber(positions.getStartPosition(unit, field))));
                        row.put("key", resolve(create.get(0), scope, name));
                        row.put("label", resolve(create.get(1), scope, name));
                        row.put("type_expression", create.get(3).toString());
                        row.put("default_expression", create.get(2).toString());
                        row.put("in_gaml", resolve(create.get(4), scope, name));
                        row.put("pane", resolveDefaultPane());
                        row.put("group", "");
                        row.put("hidden", "false"); row.put("in_player", "true");
                        row.put("restart_required", "false"); row.put("disabled", "false");
                        for (var call : calls.subList(1, calls.size())) {
                            var args = call.getArguments();
                            switch (method(call)) {
                                case "in" -> {
                                    if (args.size() == 2) {
                                        row.put("pane", resolve(args.get(0), scope, name));
                                        row.put("group", resolve(args.get(1), scope, name));
                                    } else warnings.add(name + ": unsupported in arity");
                                }
                                case "named" -> { if (args.size() == 1) row.put("label", resolve(args.get(0), scope, name)); }
                                case "inPlayer" -> { if (args.size() == 1) row.put("in_player", resolve(args.get(0), scope, name)); }
                                case "hidden" -> row.put("hidden", "true");
                                case "restartRequired" -> row.put("restart_required", "true");
                                case "disabled" -> row.put("disabled", "true");
                                default -> { /* Other modifiers do not affect the exported fields. */ }
                            }
                        }
                        if (row.get("pane").equals("UNRESOLVED(default pane)"))
                            warnings.add(name + ": default pane could not be resolved");
                        rows.add(row);
                    }
                    return null;
                }
                String resolveDefaultPane() {
                    var definition = constants.get("GamaPreferences.Interface.NAME");
                    return definition == null ? "UNRESOLVED(default pane)" : resolve(definition.value(), definition.scope(), "default pane");
                }
            }.scan(unit, "");
        }
        if (rows.isEmpty()) throw new IllegalArgumentException("No Pref fields with create(...) initializers found");
        Set<String> keys = new HashSet<>();
        for (var row : rows) if (!keys.add(row.get("key"))) warnings.add("duplicate key: " + row.get("key"));
        String digest = HexFormat.of().formatHex(MessageDigest.getInstance("SHA-256").digest(Files.readAllBytes(source)));
        String json = "{\n  \"source\": " + escape(source.toAbsolutePath().normalize().toString())
                + ",\n  \"sha256\": " + escape(digest) + ",\n  \"mode\": \"source-ast\",\n  \"preferences\": [\n    "
                + String.join(",\n    ", rows.stream().map(PreferencesFromSource::object).toList())
                + "\n  ],\n  \"warnings\": [" + String.join(", ", warnings.stream().map(PreferencesFromSource::escape).toList()) + "]\n}\n";
        if (output.toAbsolutePath().normalize().equals(source.toAbsolutePath().normalize()))
            throw new IllegalArgumentException("Output must not overwrite the source");
        Files.createDirectories(output.toAbsolutePath().getParent());
        Files.writeString(output, json, StandardCharsets.UTF_8);
        System.err.println("preferences=" + rows.size() + " warnings=" + warnings.size());
        if (!warnings.isEmpty()) System.exit(1);
    }

    public static void main(String[] args) {
        if (args.length != 2) {
            System.err.println("Usage: java PreferencesFromSource.java <GamaPreferences.java> <output.json>");
            System.exit(2);
        }
        try { new PreferencesFromSource().run(Path.of(args[0]), Path.of(args[1])); }
        catch (Exception error) { System.err.println(error.getMessage()); System.exit(2); }
    }
}
