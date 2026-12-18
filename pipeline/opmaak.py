#!/usr/bin/env python3
"""Zet content.json in de vaste opmaak: een sleutel per regel (indent=1).

Zo kan git wijzigingen per regel samenvoegen als twee rondes tegelijk schrijven, en is
in de geschiedenis per kaart te zien wat er veranderde. Draait in de slim-Action; een
ronde die content.json compact wegschrijft wordt hiermee vanzelf rechtgezet.
"""
import json, os
pad = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'content.json')
oud = open(pad, encoding='utf-8').read()
nieuw = json.dumps(json.loads(oud), ensure_ascii=False, indent=1) + '\n'
if nieuw != oud:
    open(pad, 'w', encoding='utf-8').write(nieuw)
    print('content.json opnieuw opgemaakt')
