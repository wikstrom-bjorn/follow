# Eval – 2026-12-06

Samma case, samma steg, olika modeller. Fel är data, inte brus.

| case | leverantör | modell | steg OK | tid (s) | in/ut-tokens | kostnad (USD) | fel |
|---|---|---|---|---|---|---|---|
| Aula – cloud GPU (issue #98) | subq | subq-savant-1.4 | 3/3 | 204.6 | 3220/23965 | 0.0123 | – |

## Per steg

| case | modell | rep | steg | OK | poster | tid (s) | kostnad (USD) | fel |
|---|---|---|---|---|---|---|---|---|
| Aula – cloud GPU (issue #98) | subq-savant-1.4 | 1 | questions | ja | 3 | 17.9 | 0.0009 | – |
| Aula – cloud GPU (issue #98) | subq-savant-1.4 | 1 | cards | ja | 3 | 108.8 | 0.0067 | – |
| Aula – cloud GPU (issue #98) | subq-savant-1.4 | 1 | premortem | ja | 3 | 77.9 | 0.0047 | – |
