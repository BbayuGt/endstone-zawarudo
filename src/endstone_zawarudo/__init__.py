from endstone_zawarudo.zawarudo import ZaWarudo

__all__ = ["ZaWarudo"]

[project.entry-points."endstone"]
zawarudo = "endstone_zawarudo:ZaWarudo"
