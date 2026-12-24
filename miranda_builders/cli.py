import argparse, json
from . import __version__
from .core import Store
from .webapp import serve


def main(argv=None):
    p = argparse.ArgumentParser(prog="miranda-builders")
    p.add_argument("--version", action="version", version=f"Miranda Builders {__version__}")
    sub = p.add_subparsers(dest="cmd")
    s = sub.add_parser("serve"); s.add_argument("--port", type=int, default=8772)
    c = sub.add_parser("create"); c.add_argument("name"); c.add_argument("idea")
    c.add_argument("--audience", default=""); c.add_argument("--template", default="saas")
    sub.add_parser("status")
    args = p.parse_args(argv)
    if args.cmd == "create":
        print(json.dumps(Store().create_project(args.name, args.idea, args.audience, args.template), ensure_ascii=False, indent=2))
    elif args.cmd == "status":
        print(json.dumps(Store().metrics(), ensure_ascii=False, indent=2))
    else:
        serve(getattr(args, "port", 8772))
    return 0
