# -*- coding: utf-8 -*-
"""xtransfer.com 收款网关配置校验。"""
import sys

SITE_DOMAIN = "xtransfer.com"
REQUIRED_TOP = ("app", "network", "channels", "datasource", "redis", "sandbox", "ops_contact")
ALLOWED_POOLS = ("203.0.113.0/24", "198.51.100.0/24", "192.0.2.0/24")


def check(conf):
    problems = []
    for key in REQUIRED_TOP:
        if key not in conf:
            problems.append("missing top-level: %s" % key)
    app = conf.get("app", {})
    if app.get("site_domain") != SITE_DOMAIN:
        problems.append("site_domain mismatch: %s" % app.get("site_domain"))
    for pool in conf.get("network", {}).get("allowed_pools", []):
        if pool not in ALLOWED_POOLS:
            problems.append("pool outside allowed range: %s" % pool)
    for ch in conf.get("channels", []):
        if not ch.get("endpoint"):
            problems.append("channel without endpoint: %s" % ch.get("code"))
    return problems


def load(path):
    try:
        import yaml
        return yaml.safe_load(open(path, encoding="utf-8"))
    except ImportError:
        return {}


def main(argv):
    path = argv[argv.index("--conf") + 1] if "--conf" in argv else "config/application-prod.yml"
    problems = check(load(path))
    for p in problems:
        print("[WARN]", p)
    print("site_domain=%s problems=%d" % (SITE_DOMAIN, len(problems)))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
