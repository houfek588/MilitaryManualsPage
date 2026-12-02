"""Jednotné ukládání YAML stran (dlouhé odstavce jako literal bloky `|-`, UTF-8 bez zalomení řádků)."""
import yaml


class Dumper(yaml.SafeDumper):
    pass


def _str(dumper, s):
    if '\n' in s or len(s) > 70:
        return dumper.represent_scalar('tag:yaml.org,2002:str', s, style='|')
    return dumper.represent_scalar('tag:yaml.org,2002:str', s)


Dumper.add_representer(str, _str)


def dump(obj, path):
    """Zapíše slovník strany do YAML souboru s ořezem koncových mezer (kvůli literal stylu)."""
    def fix(o):
        if isinstance(o, dict):
            return {k: fix(v) for k, v in o.items()}
        if isinstance(o, list):
            return [fix(v) for v in o]
        if isinstance(o, str):
            return '\n'.join(x.rstrip() for x in o.split('\n')).strip()
        return o

    path.write_text(
        yaml.dump(fix(obj), Dumper=Dumper, allow_unicode=True, sort_keys=False, width=10_000),
        encoding='utf-8',
    )
