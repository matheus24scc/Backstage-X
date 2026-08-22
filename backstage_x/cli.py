import argparse, os
from backstage_x import core

def main(argv=None):
    p = argparse.ArgumentParser(prog="Backstage-X", description="Gera esqueleto de plugin Backstage.")
    p.add_argument("name")
    p.add_argument("--dest", default=".")
    args = p.parse_args(argv)
    dest, files = core.scaffold(args.name, args.dest)
    print("plugin gerado em %s: %s" % (dest, ", ".join(files)))
    return 0
