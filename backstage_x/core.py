import os, json

def scaffold(name, dest):
    dest = os.path.join(dest, name)
    os.makedirs(os.path.join(dest, "src"), exist_ok=True)
    pkg_json = json.dumps({
        "name": "@matheus24scc/plugin-%s" % name,
        "version": "0.1.0",
        "main": "src/index.ts",
        "dependencies": {"@backstage/core-plugin-api": "^1.0.0"},
    }, indent=2)
    index_ts = "export default function plugin%s() { return { id: '%s' }; }\n" % (name, name)
    plugin_ts = "export const PLUGIN_ID = '%s';\n" % name
    written = []
    for rel, content in [("package.json", pkg_json), ("src/index.ts", index_ts), ("src/plugin.ts", plugin_ts)]:
        p = os.path.join(dest, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w") as f:
            f.write(content)
        written.append(rel)
    return dest, written
