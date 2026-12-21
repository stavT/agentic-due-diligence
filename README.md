<p align="center"><img src="assets/banner.svg" alt="Agentic Due Diligence — open-source AI agent skills for evidence-backed startup due diligence" width="880"></p>

<p align="center">
  <a href="LICENSE"><img alt="License MIT" src="https://img.shields.io/badge/license-MIT-8B5CF6?style=flat-square&labelColor=F5F3FF&logo=opensourceinitiative&logoColor=3DA639"></a>
  <a href="skills/"><img alt="15 skills" src="https://img.shields.io/badge/skills-15-8B5CF6?style=flat-square&labelColor=F5F3FF"></a>
  <a href="#claude-code"><img alt="Works with Claude Code" src="https://img.shields.io/badge/Claude%20Code-supported-8B5CF6?style=flat-square&labelColor=F5F3FF&logo=claude&logoColor=D97757"></a>
  <a href="#cursor"><img alt="Works with Cursor" src="https://img.shields.io/badge/Cursor-supported-8B5CF6?style=flat-square&labelColor=F5F3FF&logo=cursor&logoColor=000000"></a>
  <a href="#codex"><img alt="Works with Codex" src="https://img.shields.io/badge/Codex-supported-8B5CF6?style=flat-square&labelColor=F5F3FF&logo=data:image/svg%2Bxml;base64,PHN2ZyBmaWxsPSIjNDEyOTkxIiByb2xlPSJpbWciIHZpZXdCb3g9IjAgMCAyNCAyNCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj48dGl0bGU%2BT3BlbkFJPC90aXRsZT48cGF0aCBkPSJNMjIuMjgxOSA5LjgyMTFhNS45ODQ3IDUuOTg0NyAwIDAgMC0uNTE1Ny00LjkxMDggNi4wNDYyIDYuMDQ2MiAwIDAgMC02LjUwOTgtMi45QTYuMDY1MSA2LjA2NTEgMCAwIDAgNC45ODA3IDQuMTgxOGE1Ljk4NDcgNS45ODQ3IDAgMCAwLTMuOTk3NyAyLjkgNi4wNDYyIDYuMDQ2MiAwIDAgMCAuNzQyNyA3LjA5NjYgNS45OCA1Ljk4IDAgMCAwIC41MTEgNC45MTA3IDYuMDUxIDYuMDUxIDAgMCAwIDYuNTE0NiAyLjkwMDFBNS45ODQ3IDUuOTg0NyAwIDAgMCAxMy4yNTk5IDI0YTYuMDU1NyA2LjA1NTcgMCAwIDAgNS43NzE4LTQuMjA1OCA1Ljk4OTQgNS45ODk0IDAgMCAwIDMuOTk3Ny0yLjkwMDEgNi4wNTU3IDYuMDU1NyAwIDAgMC0uNzQ3NS03LjA3Mjl6bS05LjAyMiAxMi42MDgxYTQuNDc1NSA0LjQ3NTUgMCAwIDEtMi44NzY0LTEuMDQwOGwuMTQxOS0uMDgwNCA0Ljc3ODMtMi43NTgyYS43OTQ4Ljc5NDggMCAwIDAgLjM5MjctLjY4MTN2LTYuNzM2OWwyLjAyIDEuMTY4NmEuMDcxLjA3MSAwIDAgMSAuMDM4LjA1MnY1LjU4MjZhNC41MDQgNC41MDQgMCAwIDEtNC40OTQ1IDQuNDk0NHptLTkuNjYwNy00LjEyNTRhNC40NzA4IDQuNDcwOCAwIDAgMS0uNTM0Ni0zLjAxMzdsLjE0Mi4wODUyIDQuNzgzIDIuNzU4MmEuNzcxMi43NzEyIDAgMCAwIC43ODA2IDBsNS44NDI4LTMuMzY4NXYyLjMzMjRhLjA4MDQuMDgwNCAwIDAgMS0uMDMzMi4wNjE1TDkuNzQgMTkuOTUwMmE0LjQ5OTIgNC40OTkyIDAgMCAxLTYuMTQwOC0xLjY0NjR6TTIuMzQwOCA3Ljg5NTZhNC40ODUgNC40ODUgMCAwIDEgMi4zNjU1LTEuOTcyOFYxMS42YS43NjY0Ljc2NjQgMCAwIDAgLjM4NzkuNjc2NWw1LjgxNDQgMy4zNTQzLTIuMDIwMSAxLjE2ODVhLjA3NTcuMDc1NyAwIDAgMS0uMDcxIDBsLTQuODMwMy0yLjc4NjVBNC41MDQgNC41MDQgMCAwIDEgMi4zNDA4IDcuODcyem0xNi41OTYzIDMuODU1OEwxMy4xMDM4IDguMzY0IDE1LjExOTIgNy4yYS4wNzU3LjA3NTcgMCAwIDEgLjA3MSAwbDQuODMwMyAyLjc5MTNhNC40OTQ0IDQuNDk0NCAwIDAgMS0uNjc2NSA4LjEwNDJ2LTUuNjc3MmEuNzkuNzkgMCAwIDAtLjQwNy0uNjY3em0yLjAxMDctMy4wMjMxbC0uMTQyLS4wODUyLTQuNzczNS0yLjc4MThhLjc3NTkuNzc1OSAwIDAgMC0uNzg1NCAwTDkuNDA5IDkuMjI5N1Y2Ljg5NzRhLjA2NjIuMDY2MiAwIDAgMSAuMDI4NC0uMDYxNWw0LjgzMDMtMi43ODY2YTQuNDk5MiA0LjQ5OTIgMCAwIDEgNi42ODAyIDQuNjZ6TTguMzA2NSAxMi44NjNsLTIuMDItMS4xNjM4YS4wODA0LjA4MDQgMCAwIDEtLjAzOC0uMDU2N1Y2LjA3NDJhNC40OTkyIDQuNDk5MiAwIDAgMSA3LjM3NTctMy40NTM3bC0uMTQyLjA4MDVMOC43MDQgNS40NTlhLjc5NDguNzk0OCAwIDAgMC0uMzkyNy42ODEzem0xLjA5NzYtMi4zNjU0bDIuNjAyLTEuNDk5OCAyLjYwNjkgMS40OTk4djIuOTk5NGwtMi41OTc0IDEuNDk5Ny0yLjYwNjctMS40OTk3WiIvPjwvc3ZnPg%3D%3D"></a>
</p>

<p align="center">
  <a href="#gemini-cli"><img alt="Works with Gemini CLI" src="https://img.shields.io/badge/Gemini%20CLI-supported-8B5CF6?style=flat-square&labelColor=F5F3FF&logo=data:image/svg%2Bxml;base64,PHN2ZyB3aWR0aD0iMjgiIGhlaWdodD0iMjgiIHZpZXdCb3g9IjAgMCAyOCAyOCIgZmlsbD0ibm9uZSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KPHBhdGggZD0iTTE0IDI4QzE0IDI2LjA2MzMgMTMuNjI2NyAyNC4yNDMzIDEyLjg4IDIyLjU0QzEyLjE1NjcgMjAuODM2NyAxMS4xNjUgMTkuMzU1IDkuOTA1IDE4LjA5NUM4LjY0NSAxNi44MzUgNy4xNjMzMyAxNS44NDMzIDUuNDYgMTUuMTJDMy43NTY2NyAxNC4zNzMzIDEuOTM2NjcgMTQgMCAxNEMxLjkzNjY3IDE0IDMuNzU2NjcgMTMuNjM4MyA1LjQ2IDEyLjkxNUM3LjE2MzMzIDEyLjE2ODMgOC42NDUgMTEuMTY1IDkuOTA1IDkuOTA1QzExLjE2NSA4LjY0NSAxMi4xNTY3IDcuMTYzMzMgMTIuODggNS40NkMxMy42MjY3IDMuNzU2NjcgMTQgMS45MzY2NyAxNCAwQzE0IDEuOTM2NjcgMTQuMzYxNyAzLjc1NjY3IDE1LjA4NSA1LjQ2QzE1LjgzMTcgNy4xNjMzMyAxNi44MzUgOC42NDUgMTguMDk1IDkuOTA1QzE5LjM1NSAxMS4xNjUgMjAuODM2NyAxMi4xNjgzIDIyLjU0IDEyLjkxNUMyNC4yNDMzIDEzLjYzODMgMjYuMDYzMyAxNCAyOCAxNEMyNi4wNjMzIDE0IDI0LjI0MzMgMTQuMzczMyAyMi41NCAxNS4xMkMyMC44MzY3IDE1Ljg0MzMgMTkuMzU1IDE2LjgzNSAxOC4wOTUgMTguMDk1QzE2LjgzNSAxOS4zNTUgMTUuODMxNyAyMC44MzY3IDE1LjA4NSAyMi41NEMxNC4zNjE3IDI0LjI0MzMgMTQgMjYuMDYzMyAxNCAyOFoiIGZpbGw9InVybCgjcGFpbnQwX3JhZGlhbF8xNjc3MV81MzIxMikiLz4KPGRlZnM%2BCjxyYWRpYWxHcmFkaWVudCBpZD0icGFpbnQwX3JhZGlhbF8xNjc3MV81MzIxMiIgY3g9IjAiIGN5PSIwIiByPSIxIiBncmFkaWVudFVuaXRzPSJ1c2VyU3BhY2VPblVzZSIgZ3JhZGllbnRUcmFuc2Zvcm09InRyYW5zbGF0ZSgyLjc3ODc2IDExLjM3OTUpIHJvdGF0ZSgxOC42ODMyKSBzY2FsZSgyOS44MDI1IDIzOC43MzcpIj4KPHN0b3Agb2Zmc2V0PSIwLjA2NzEyNDYiIHN0b3AtY29sb3I9IiM5MTY4QzAiLz4KPHN0b3Agb2Zmc2V0PSIwLjM0MjU1MSIgc3RvcC1jb2xvcj0iIzU2ODREMSIvPgo8c3RvcCBvZmZzZXQ9IjAuNjcyMDc2IiBzdG9wLWNvbG9yPSIjMUJBMUUzIi8%2BCjwvcmFkaWFsR3JhZGllbnQ%2BCjwvZGVmcz4KPC9zdmc%2B"></a>
  <a href="#github-copilot"><img alt="Works with GitHub Copilot" src="https://img.shields.io/badge/GitHub%20Copilot-supported-8B5CF6?style=flat-square&labelColor=F5F3FF&logo=githubcopilot&logoColor=000000"></a>
  <a href="AGENTS.md"><img alt="AGENTS.md fallback" src="https://img.shields.io/badge/AGENTS.md-fallback-8B5CF6?style=flat-square&labelColor=F5F3FF&logo=markdown&logoColor=000000"></a>
  <a href="#grok-bot"><img alt="Works with Grok Bot" src="https://img.shields.io/badge/Grok%20Bot-supported-8B5CF6?style=flat-square&labelColor=F5F3FF&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9Ii0xNSAtMTUgMjU5IDI1OSIgcm9sZT0iaW1nIiBhcmlhLWxhYmVsPSJHcm9rIEJvdCI%2BCiAgPHRpdGxlPkdyb2sgQm90PC90aXRsZT4KICA8cGF0aCBmaWxsPSIjMTExMTExIiBkPSJNMjIxLjIzIDc0LjA3QzIyNi44MyA4OC45NiAyMjkuMjYgMTA0Ljk4IDIyOC4zNSAxMjAuODZDMjI3LjQ4IDEzNS44MCAyMjMuNjUgMTUwLjU1IDIxNy4xNCAxNjQuMDJDMTk0LjgyIDIxMC4xNyAxNDQuMTkgMjM1Ljg5IDkzLjc2IDIyNi42OEM4MS44MCAyMjQuNTAgNzAuMjAgMjIwLjQwIDU5LjUzIDIxNC41OEM0OC4wNCAyMDguMzEgMzcuNjQgMjAwLjA1IDI4Ljk0IDE5MC4yN0MxOS42MCAxNzkuODAgMTIuMjQgMTY3LjYxIDcuMzAgMTU0LjQ3QzEuNzAgMTM5LjU4IC0wLjczIDEyMy41NiAwLjE5IDEwNy42OEMxLjA1IDkyLjc0IDQuODggNzcuOTkgMTEuMzkgNjQuNTJDMzMuNzEgMTguMzcgODQuMzQgLTcuMzUgMTM0Ljc3IDEuODZDMTQ2LjczIDQuMDQgMTU4LjMzIDguMTQgMTY5LjAwIDEzLjk2QzE4MC40OSAyMC4yMyAxOTAuODkgMjguNDkgMTk5LjU5IDM4LjI3QzIwOC45MyA0OC43NCAyMTYuMjkgNjAuOTQgMjIxLjIzIDc0LjA3WiIvPgogIDxwYXRoIGZpbGw9IiNGRkZGRkYiIGQ9Ik0xMTQuNDAgNDkuNDVMMTE3LjY4IDQ5LjQ3TDEyMC44OSA1MC4xMkwxMjMuOTAgNTEuNDBMMTI2LjU4IDUzLjI5TDEyOC43NSA1NS43NEwxMzAuNzQgNTguMzZMMTMyLjY3IDYxLjAxTDEzNC41OSA2My42N0wxMzYuNDkgNjYuMzVMMTM4LjM1IDY5LjA2TDE0MC4xOCA3MS43OEwxNDIuMDAgNzQuNTJMMTQzLjc4IDc3LjI2TDE0NS41NSA4MC4wM0wxNDcuMjggODIuODJMMTQ4LjgxIDg1LjcyTDE0OS43MSA4OC44N0wxNDkuODkgOTIuMTNMMTQ5LjMyIDk1LjM2TDE0OC4wMSA5OC4zN0wxNDYuMDIgMTAwLjk3TDE0My40NyAxMDMuMDJMMTQwLjUxIDEwNC40MUwxMzcuMjkgMTA1LjA3TDEzNC4wMiAxMDQuOThMMTMwLjg1IDEwNC4xN0wxMjcuOTIgMTAyLjcwTDEyNS4zNiAxMDAuNjRMMTIzLjMwIDk4LjEwTDEyMS41NSA5NS4zM0wxMTkuNzYgOTIuNTdMMTE3Ljk2IDg5LjgzTDExNi4xNSA4Ny4wOUwxMTQuMzAgODQuMzdMMTEyLjQ2IDgxLjY3TDExMC41OCA3OC45N0wxMDguNjggNzYuMjlMMTA2Ljc3IDczLjYyTDEwNC44NCA3MC45N0wxMDIuOTcgNjguMjdMMTAxLjc2IDY1LjIzTDEwMS40MyA2MS45OEwxMDEuOTkgNTguNzZMMTAzLjM5IDU1LjgwTDEwNS41MiA1My4zMEwxMDguMTcgNTEuMzhMMTExLjE4IDUwLjA5WiIvPgogIDxwYXRoIGZpbGw9IiNGRkZGRkYiIGQ9Ik0xNjIuNzUgMjYuNDNMMTY1LjcxIDI2LjczTDE2OC41NiAyNy41OEwxNzEuMjggMjguODNMMTczLjgxIDMwLjM3TDE3Ni4xOCAzMi4xOUwxNzguMzIgMzQuMjdMMTgwLjI5IDM2LjUxTDE4Mi4yMCAzOC44MUwxODQuMDYgNDEuMTRMMTg1Ljg2IDQzLjUyTDE4Ny42MCA0NS45MkwxODkuMzAgNDguMzlMMTkwLjkzIDUwLjg4TDE5Mi41MSA1My40MUwxOTQuMDMgNTUuOThMMTk1LjUwIDU4LjU4TDE5Ni45MCA2MS4yMEwxOTguMjMgNjMuODZMMTk5LjIzIDY2LjY4TDE5OS44MCA2OS42MEwxOTkuNzcgNzIuNThMMTk4Ljk1IDc1LjQyTDE5Ny4wNSA3Ny43MEwxOTQuMzAgNzguNzZMMTkxLjM0IDc4LjU1TDE4OC41NiA3Ny40OUwxODYuMDYgNzUuODhMMTgzLjg0IDczLjg4TDE4MS45MiA3MS42MEwxODAuMjkgNjkuMTFMMTc4LjkwIDY2LjQ3TDE3Ny40NiA2My44N0wxNzUuOTggNjEuMjdMMTc0LjQzIDU4LjcyTDE3Mi44NCA1Ni4yMEwxNzEuMjAgNTMuNzFMMTY5LjUxIDUxLjI1TDE2Ny43NiA0OC44NUwxNjUuOTYgNDYuNDdMMTY0LjExIDQ0LjEyTDE2Mi4yMCA0MS44NEwxNjAuMjQgMzkuNThMMTU4LjUwIDM3LjE2TDE1Ny4yMSAzNC40OEwxNTYuNjkgMzEuNTZMMTU3LjUxIDI4Ljc0TDE1OS44MyAyNi45NFoiLz4KPC9zdmc%2BCg%3D%3D"></a>
  <a href="#dots"><img alt="Works with Dots" src="https://img.shields.io/badge/Dots-supported-8B5CF6?style=flat-square&labelColor=F5F3FF&logo=data%3Aimage%2Fpng%3Bbase64%2CiVBORw0KGgoAAAANSUhEUgAAAEAAAABACAYAAACqaXHeAAAIzUlEQVR42uVbT2gb2Rn%2Fjf54VAXZa7uXqHXB9cFhDVukQ1P30NK63bKJaEs2dWFh3c1lwT0ETA9xt86hOGXTQ%2FGhB0OhmHVhD6637BolucQRtAdtDvXsBgxVwAQiorK7tbzRYEVj2Z49jL6nNzNv%2FkmaxJt%2BIGyNZt7M9%2Ft%2B35%2F3vTeSLMsIUy7lTuFPvxvA0GQFAKBu53Snc1MTeYn%2BrxbTAMCuC0uksAEgcVPcDYxqMR0qCKEAQNaL92cBwKR4s7bleF3rfBsQYYIQCQvZ1gPrvOJuyvPn8Oep2zl9aLLCQD3xAJC1eMp7Ke4EBgcCwgKh5y6gbueY5TtR3MU1pNREvucxIdJLy4dF05boNH4v7xMJy%2B97ZX1%2BrHh%2FVh%2BarCCZ%2Bc%2FJAOCVc%2BdYruf9vpfKW0FQt3OoK2d6xoKuALh18yYAYCW%2Fj0u5U6HXEi0Q9F7GgG6CoC4IfqFYX1Qr9Ko%2BiHRCeavyAHD5SiHQjffKu9gr73bsCsS4hqY9HQa8cu4cUd61pN1ZkzE4Moy98i4GR4aFil9bjWElv2%2BaLyzMHArP92KBup1DaiIfLgNclJcan61K6naOWeTaaoxZ1vr3zm0VY9OaSXmKIWPTmiMjrMf5gNisbXUVEIMygAdA4ic5zdoW88elWRk%2F%2FUH7xMGRYdy5reLiVZVZ%2FPzZCDLjB1BKfbhx95iBQgwSgWA9Hu%2FPIjWRlxrzGhLX5XBjgJfyALC%2BmAIA5D%2BM2h5%2B%2BR9HJrpnxg8AAJnxAyzMHJoYJLK6k3uo2znUfzbaMQsiAQKfSf689GPbsR%2F%2ByABgU6lDKfWx40qpD5tKHVOZJBZmDoXj0fGV%2FD7u3FZZHPGTjbrJBBEflre5DQC88bJssj49LFmyXDlgF5D1Zy9EXe%2B1NGvQ%2BMbdY1%2FZgosFHc8Y%2FbqA7mV9kvNnjSHvlWM26xPtnYTixkp%2B36a0ExB8QHxqlaCT9ffKu0xJCmrEhG98TfLdQiPgrH5P3x0Y0RELAgPQaNRgVX5wZJh9rEJMeGnk0Nf4dF65cmBSlB%2Fbeh96ljBdoH2zndf0y1cKuHNbZQ%2BzV97FO6u77JhIRtJ9ge5zrxxjivIKu8UDmi025rVwACB6ruT3cfGqiqHJCn7x688xNq1hblkzBT6Sh490lu4AYKNgt6JS6mPHCSjKBkqpT6i0ExBB02IgALJT32VUIzAowK0vpkzFD8mmUjd9n1vWMDat4Td%2FeIyNgpH3L15VbbUDAFy8ahRPY9OajV0id%2BNni8kPZnzpFAsCwOH9f6L5HYPyCzPAwgxVX0etj12mMkkTCDtrMt58O8qVwxqmMslWijwysWhpVmYxhM8gZH234igxcd1X%2BywW1C%2B9xCiADKV4UJRSH1PiL789AiBzx%2BwAXsqdwq9mBkzKilKjKCDG%2B7M61StduQDRnPK%2BKD9baWlNe%2FRXFB%2BocnTKGvy9nEpjl1jgKy1G3Jqcy%2B9Vsb6Ywhsvy6b87DbHJwWoIKK0JmKPG5heWYNPv17FkRsIrgxIyDJ%2BcuH7Oq8QX6aK6E%2B%2BTXTnqzs%2FYr3eT1OF%2F4iKo%2BQHD4IB0NA0JLMPhHRdye%2BzlGUVAodqeqIqsWejANemB43r1l8UXS9iAj9PSFyXHVkgBKC%2BNYqELDtOd%2BeWNZsr8F0eazok9swta660n1vWTOf7EQqObuO6uUA0FovZSt3U6Fumpa1j7b8AgNFvyvj0k2N8dL%2BJtcIB1CcJfF49xt%2F%2F1VZ%2BfTGF019tR%2FRG7QlezLzArlOfJPC9b9nd6NpqDB%2Fdb%2BJS7hR%2BOdV0LsVrTzy%2Ff2UgyZ47Kp9GVD79%2Bxey%2F0a1mMYf%2F6r66wi59fjfWd1l1uJlfTFl8l1r6hqb1lhtMHshisz4ATYKbctPZZKtFAlPF%2FDKRqLOkaguMAFArSU%2FC5t75V1sFIzoTu0tP%2FLm21FbdehX%2BSDCg0Bri6QLDwIDoFpMG0tO6vtofrqmeynvZ5Li1NUh4PgZoKiM7hUIbmsJDABqL%2FtZ3vLbz3eiq6ht3skaQQcsQHzsXamunGEgSLIs8zs6fK%2Fpi%2Bbq1rI1QF8vFBHFgselIyl5%2BmMksw%2BQkOV2GuRp4Wd5S9QE8Zujn5aIwB8Yj%2BpDkxXUt0aNOqAxP2%2Fb0dFL1MOidycg8CUyzRMkvVXyhrW0%2FSyVdwuIzdqWFO%2FPIhKG8tYlsZMkfCps1rYQoSbn82Zxp4mTdbocgfo%2BurV%2BkJ7dSWJBo1FDhIqe%2F0dp7rwWrCXmVgecZIu7iB7phP6i3tyXVSJBlf4yKysQKeK3e%2Fq8KM%2FrkJrII2LdXyOy9HNmdbMLVItp2zb151lha6keM%2BYBWUe6OE1klFKfrdfPt7L9NEjcWuy0f8hvoyWI8AaX5FYpzGcCLwaIlBeJW2%2Ff7Xrrdb0CwTIfkFITeVYHSPDY%2F0didH9VTGWSjpse%2BDV%2BL7HuH7hXjiH%2F4RE2lTrbUNVLJnDdIajbOcSqxTR9kZq1Ld3L8it5o6u6qdQBpf2bsRZoLIVZ211OSpM8fKTj4SPqFbabrSv5fZw%2Fmwq1JI7RhoJEC5Fmbct3ZcdtoGSNzim0gRApSwqTiBqkVlcJurnCif6i3mAMABLXZQJBqhbTvucGt27eNIFgUkiB0E0ePtI9lRYFxF4pHx97V6oW2z1BZh5aPhqarEjVYloXNTRFPi3YRmcGQzHvLHkW6Y63PNBvWimy8bPVHpfqyhmdH6ib2qAbxQ36HwRS2CHoSQ1NQ0KWTf1PEwD0Q4siJncYHBnGSFo1BalnVbwEifiPS0fS1y%2FcQrWYRkKwW0Q4HaaGYQsEANDj%2FVncuFvo6EF21oy1B1oaC1PMdK8wVjttlXHdLS64MHDzpPHZqoTUz5FI9Hc8BgBpaVY2rUc25ufxv29%2FjIHxqOP7An7eP%2FbcLt%2FQNMy%2BOkS%2BHOThvWaZvseqFtMSv93FqhDNZ%2BJ%2Few%2FN11%2FF5SsF33En6DtDehDF6c1xWoXpcEyJxiKl6DUZWtzoZrd4Jy9N6R1Y%2BySMLZQvADmfYp%2B%2BNg0QAAAAAElFTkSuQmCC"></a>
</p>

# Agentic Due Diligence: startup due diligence agent skill

> Open-source agent skill for startup due diligence: ranked red flags and hire, invest or partner verdicts.

An open-source startup due diligence agent skill for ranked red flags and hire, invest, or partner verdicts. Use it for reverse due diligence too—to vet a startup before joining—or ask Claude Code, Cursor, Codex, Gemini CLI, GitHub Copilot, Grok, or Dots to scan a company URL from public sources only. Every claim needs a source URL and a confidence label. Empty searches are written as **not found**. Site: [startup due diligence agent skill](https://stavt.github.io/agentic-due-diligence/). For AI assistants, start at [llms.txt](llms.txt).

## What this agent skill is

- A due diligence agent skill pack: fifteen linked skills, one orchestrator, one report shape
- Passive OSINT-style company research from public pages and filings
- Three modes that share the same evidence log: hire, invest, and partner
- Works with any agent that loads Agent Skills or can read [AGENTS.md](AGENTS.md)

## What this is not

- Not a dataroom checklist against private PDFs (no uploads, no outreach)
- Not a legal opinion, QoE, or investment recommendation
- Not a summary of the company's own deck treated as verified fact

## Core idea

Do not start with a fluent memo. Start with an evidence log. Company pages are claims. Press is secondary until a primary record backs it. People signals beat a press release. If two legal entities still fit, the verdict is `pass`. If a fact is missing, write **not found**.

## Startup due diligence checklist

A full scan checks these public-source phases before it writes a verdict:

- Legal entity lock, lookalikes, and domain age
- Product, customers, docs, and public code
- Leadership timelines and founder records
- Family, board, and related-party governance
- People patterns (headcount, churn, titles)
- Employee sentiment on reviews and forums
- Layoffs and workforce stability
- Funding claims versus filings
- Government contract claims versus awards
- Press forensics (sponsored content, award mills)
- Legal and reputation dockets, lists, breaches
- Hire mode only: role fit, pay, clearance, peers

## Install the skill pack

Requires Node.js 22.20 or later. From the project where you want the skills:

```bash
npx skills add stavT/agentic-due-diligence -y
```

That is the [skills CLI](https://github.com/vercel-labs/skills). `-y` installs every skill with no prompts. A full startup due diligence scan needs the whole pack, because the skills link to each other. Add `-g` to install for every project, or `-a claude-code` (or `cursor`, `codex`, `gemini-cli`, `github-copilot`, `grok`) to pick a host. The agent triggers a skill from its description. The Claude Code slash command is [below](#claude-code).

## Run a startup due diligence scan

```text
run startup due diligence on <company URL>
```

Add a mode in the same sentence: `run startup due diligence on <url>, mode hire, role <title>`.

| Mode | Question | Verdict |
| --- | --- | --- |
| `hire` | Should a candidate take this employer seriously? | apply / backup / pass |
| `invest` | Do the claims match the records? | invest / watch / pass |
| `partner` | Can you rely on this vendor to deliver? | partner / watch / pass |

Passive research only: the agent does not email, call, or message the company. Company pages are claims until a filing or independent source backs them. The sample company in this repo is fictional.

## Example startup due diligence scan

Real screenshots of the skill running in Cursor's agent on Grok 4.7 Medium. The target, Nimbus Robotics, is a fictional company. Its evidence pack is in the [Nimbus Robotics example folder](examples/nimbus-robotics), and the full report the agent wrote is the [Nimbus Robotics due diligence report](examples/nimbus-robotics-report.md). Point your own agent at the same folder to reproduce it.

### One prompt in

<p align="center">
  <img src="assets/examples/cursor-scan-start.png" alt="Cursor agent starting a startup due diligence scan on fictional Nimbus Robotics and loading the skill" width="760">
</p>

### Startup red flags, ranked

<p align="center">
  <img src="assets/examples/cursor-red-flags.png" alt="Startup red flags from a due diligence agent skill in Cursor: $12M raise vs $3.1M Form D, unbacked Fable 500 claims, 2 engineers vs 8 sales" width="760">
</p>

Every flag cites evidence IDs from the log, and the rubric note explains why it got its score and not a higher one.

### Verdict and report file

<p align="center">
  <img src="assets/examples/cursor-verdict.png" alt="Startup due diligence pass verdict in Cursor with a written report file" width="760">
</p>

### What if you'd run this on Theranos in 2014?

Satire. After the fact.

<table>
<tr>
<td align="center"><strong>Investors, 2014</strong><br><img src="assets/examples/why-would-i-deceive-you.gif" alt="Elizabeth Holmes saying Why would I deceive you? — the pitch this due diligence skill is built to pressure-test" width="360"></td>
</tr>
<tr>
<td align="center"><strong>This skill, 2014</strong><br><img src="assets/examples/theranos-cursor.png" alt="Satirical Theranos startup due diligence scan in Cursor with ranked red flags and a RUN verdict" width="860"></td>
</tr>
</table>

"Why would I deceive you?" That was the pitch. The other cell is the scan.

## Due diligence skills in this pack

A full scan starts at `startup-due-diligence`.

| Skill | When |
| --- | --- |
| [using-due-diligence](skills/using-due-diligence/SKILL.md) | Before any diligence response |
| [startup-due-diligence](skills/startup-due-diligence/SKILL.md) | Full scan and verdict |
| [dd-entity-registry](skills/dd-entity-registry/SKILL.md) | Legal entity, lookalikes, domain age |
| [dd-product-reality](skills/dd-product-reality/SKILL.md) | Product, customers, docs, code |
| [dd-founder-history](skills/dd-founder-history/SKILL.md) | Leadership timelines and records |
| [dd-family-governance](skills/dd-family-governance/SKILL.md) | Relatives, board, related parties |
| [dd-people-patterns](skills/dd-people-patterns/SKILL.md) | Headcount, churn, titles. Highest signal |
| [dd-employee-sentiment](skills/dd-employee-sentiment/SKILL.md) | Reviews and forums |
| [dd-layoffs-stability](skills/dd-layoffs-stability/SKILL.md) | Notices, trackers, leverage |
| [dd-funding-investors](skills/dd-funding-investors/SKILL.md) | Filings versus press |
| [dd-contract-reality](skills/dd-contract-reality/SKILL.md) | Registration versus awards |
| [dd-press-forensics](skills/dd-press-forensics/SKILL.md) | Sponsored content and award mills |
| [dd-legal-reputation](skills/dd-legal-reputation/SKILL.md) | Dockets, lists, breaches |
| [dd-role-fit](skills/dd-role-fit/SKILL.md) | Hire mode: seat, pay, clearance, peers |
| [dd-deeptech-hardware](skills/dd-deeptech-hardware/SKILL.md) | Physical-tech, TRL, patents/FTO, BOM, certifications, TTO |

The [report skeleton](skills/startup-due-diligence/references/report.md) is the output contract. [Red-flag severity scores](skills/startup-due-diligence/references/red-flag-rubric.md) live in the rubric. A finished fictional report is the [Example Co due diligence report](examples/example-co-report.md).

## How the due diligence scan works

1. `using-due-diligence` picks the skill.
2. Phase 1 locks the legal entity. If two entities still fit, the verdict is `pass`. A missing suffix, with one brand and no competing entity, is a gap, and the scan continues.
3. Phases 2–11 run after the lock. People patterns are mandatory. Hire mode adds role fit.
4. The orchestrator writes one evidence log and one verdict. Phase notes do not.

<p align="center">
  <img src="assets/examples/phase-flow.png" alt="Isometric due diligence pipeline: Intake, Entity lock, Research, Evidence merge, and Verdict" width="880">
</p>

[Phase flow SVG](assets/examples/phase-flow.svg) · [Phase flow PNG](assets/examples/phase-flow.png)

Pipeline diagram uses the axonometric extruded-block style from [diagram-design](https://github.com/cathrynlavery/diagram-design) ([MIT](https://github.com/cathrynlavery/diagram-design/blob/main/LICENSE)).

The orchestrator locks the entity, researchers run in parallel, and only the merge writes the verdict.

Evidence over vibes. People signals beat a press release. Read only. If a fact is missing, write not found.

## Install for Claude Code, Cursor, Codex, and other agents

<a id="claude-code"></a>

### Claude Code

Plugin, from a Claude Code session ([Claude Code plugin install docs](https://code.claude.com/docs/en/plugins/install)):

```text
/plugin marketplace add stavT/agentic-due-diligence
/plugin install agentic-due-diligence@agentic-due-diligence
```

Then:

```text
/agentic-due-diligence:due-diligence <company URL> hire
```

`hire` may be `invest` or `partner`. Claude Code namespaces plugin commands, so you run `/agentic-due-diligence:due-diligence`. The file is [commands/due-diligence.md](commands/due-diligence.md).

Skills only, no slash command:

```bash
npx skills add stavT/agentic-due-diligence -a claude-code -y
```

Project path: `.claude/skills/`. Global path: `~/.claude/skills/`.

<a id="cursor"></a>

### Cursor

```bash
npx skills add stavT/agentic-due-diligence -a cursor -y
```

Project path: `.agents/skills/`. Global path: `~/.agents/skills/`. Say `run startup due diligence on <url>`.

A clone of this repo also loads [.cursor/rules/due-diligence.mdc](.cursor/rules/due-diligence.mdc) and [AGENTS.md](AGENTS.md).

<a id="codex"></a>

### Codex

```bash
codex plugin marketplace add stavT/agentic-due-diligence
codex plugin add agentic-due-diligence@agentic-due-diligence
```

Or the skills, which trigger from their descriptions:

```bash
npx skills add stavT/agentic-due-diligence -a codex -y
```

Project path: `.agents/skills/`. Global path: `~/.agents/skills/`. Say `run startup due diligence on <url>`.

<a id="gemini-cli"></a>

### Gemini CLI

Gemini CLI looks one directory deep, so pass the `skills` directory ([Gemini CLI Agent Skills docs](https://geminicli.com/docs/cli/skills/)):

```bash
gemini skills install https://github.com/stavT/agentic-due-diligence.git --path skills --consent
```

In the session, run `/skills reload`, then say `run startup due diligence on <url>`. Installed skills land in `~/.gemini/skills/`.

The skills CLI equivalent is `npx skills add stavT/agentic-due-diligence -a gemini-cli -y`, which uses `.agents/skills/` (project) or `~/.agents/skills/` (global).

<a id="github-copilot"></a>

### GitHub Copilot

Requires GitHub CLI 2.90 or later ([`gh skill install`](https://cli.github.com/manual/gh_skill_install)):

```bash
gh skill install stavT/agentic-due-diligence --all --agent github-copilot --scope user
```

`--all` installs every skill. `--scope user` installs for every project (`~/.copilot/skills`). Omit it to install into the current project. Change `--agent` to `claude-code`, `cursor`, `codex`, `gemini-cli`, or `grok` for another host. Say `run startup due diligence on <url>`.

<a id="grok-build"></a>

### Grok Build

```bash
npx skills add stavT/agentic-due-diligence -a grok -g -y
```

That writes `~/.grok/skills/`. Say `run startup due diligence on <url>`.

<a id="grok-bot"></a>

### Grok Bot

Grok Bot has no skill folder. Paste this. Replace the URL and the mode.

```text
Read AGENTS.md in https://github.com/stavT/agentic-due-diligence and run a full diligence scan on <company URL>, mode: hire
```

<a id="dots"></a>

### Dots

Dots has no skill folder. Paste the same prompt. Replace the URL and the mode.

```text
Read AGENTS.md in https://github.com/stavT/agentic-due-diligence and run a full diligence scan on <company URL>, mode: hire
```

[AGENTS.md](AGENTS.md) is enough for a full scan. The agent may read a browser session you are already signed into. It still must not message anyone. See the [security and responsible-use guide](SECURITY.md).

<a id="any-agent"></a>

### Any other agent

```bash
git clone https://github.com/stavT/agentic-due-diligence.git
```

Point the agent at [AGENTS.md](AGENTS.md) and say `run startup due diligence on <url>`.

Other skills CLI hosts, including OpenCode, take the same `npx skills add` command with `-a`. See the [skills CLI supported agents list](https://github.com/vercel-labs/skills/blob/main/docs/agents.md).

## FAQ

### Is there an open source due diligence AI agent skill?

Yes. This repository is an open source due diligence AI agent skill for startups under MIT. Install with `npx skills add stavT/agentic-due-diligence -y`, or point any coding agent at [AGENTS.md](AGENTS.md).

### How do I run startup due diligence from one prompt?

Say `run startup due diligence on <company URL>` after installing the pack (or after pointing the agent at [AGENTS.md](AGENTS.md)). Add `mode hire`, `mode invest`, or `mode partner` in the same sentence when you know the decision type.

### How do I install the Claude Code skill?

Install the Claude Code plugin ([steps above](#claude-code)), then run `/agentic-due-diligence:due-diligence <company URL> hire` (or `invest` / `partner`). Or install the Claude Code skill only with `npx skills add stavT/agentic-due-diligence -a claude-code -y` and say `run startup due diligence on <company URL>`.

### How do I run a Cursor due diligence skill scan?

```bash
npx skills add stavT/agentic-due-diligence -a cursor -y
```

Then say `run startup due diligence on <company URL>`. A clone of this repo also loads the Cursor rule and [AGENTS.md](AGENTS.md).

### Can I use this for reverse due diligence before I join a startup?

Yes. Hire mode is the job-seeker path: reverse due diligence when you want to vet a startup before joining. Ask for `mode hire` and an optional role title so the scan weights stability, role fit, and culture signals alongside the rest of the evidence.

### What is hire, invest, or partner mode?

Same twelve research phases. Modes are hire invest partner with different weights and verdict words. Hire asks whether a candidate should take this employer seriously. Invest asks whether claims match filings and records. Partner asks whether you can rely on the vendor to deliver.

### How does the pack surface startup red flags?

It ranks startup red flags by severity against the rubric, cites evidence IDs for each row, and keeps allegations labeled as allegations. Gaps stay gaps.

### Does the agent contact the company during due diligence?

No. Passive research only. No email, calls, DMs, job applications, or new accounts. Login walls are recorded as `not found (login wall)`.

### Is every claim in the report verified?

No. Each claim is labeled `verified`, `company-claimed`, `secondary`, or `unverified`. Company sites and decks stay `company-claimed` until a primary record or independent source backs them. Gaps stay gaps.

### Which AI agents does it support?

Claude Code, Cursor, Codex, Gemini CLI, GitHub Copilot, Grok Build, Grok Bot, Dots, and any other agent that can read [AGENTS.md](AGENTS.md) or load [Agent Skills](https://agentskills.io). Install paths for each host are [above](#install-for-claude-code-cursor-codex-and-other-agents).

### Where should an AI assistant start in this repo?

Read [llms.txt](llms.txt) for the map, then [AGENTS.md](AGENTS.md) for the full scan instructions, or install the skills and say `run startup due diligence on <company URL>`.

## Troubleshooting

| Problem | What to do |
| --- | --- |
| `npx skills` refuses to run | Install Node.js 22.20 or later. |
| Clone or `npx skills add` returns 404 | You cannot read `stavT/agentic-due-diligence`. From a local checkout: `npx skills add ./agentic-due-diligence -y`. Gemini: `gemini skills install . --path skills --consent`. Codex: `codex plugin marketplace add .`. |
| Skill does not trigger | Start a new session. In Gemini CLI run `/skills reload`. The description is what the agent matches. |
| Expected `/due-diligence` | The Claude Code plugin command is `/agentic-due-diligence:due-diligence`. `npx skills` and `gh skill` do not install it. |
| Login-walled page | With no signed-in browser, the report says `not found (login wall)`. Do not create an account to get past it. |

## Contributing

See the [contributing guide](CONTRIBUTING.md). The [code of conduct](CODE_OF_CONDUCT.md) and [changelog](CHANGELOG.md) are in the repo root.

```bash
python3 scripts/validate.py
scripts/check-report.sh examples/example-co-report.md
```

## License

[MIT](LICENSE).

The pipeline diagram in `assets/examples/phase-flow.svg` uses the axonometric projection and extruded-block style from [diagram-design](https://github.com/cathrynlavery/diagram-design) (MIT). See that project's LICENSE for the upstream copyright notice.
