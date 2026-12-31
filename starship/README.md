# Starship

Không cần palette riêng. Dùng tên màu ANSI (`green`, `blue`, `cyan`, `purple`, `yellow`, `red`, `bright-black`, `bright-green`) để prompt tự theo theme lieu-dark / lieu-light của terminal.

```toml
[directory]
style = "green bold"

[git_branch]
style = "blue bold"

[git_status]
style = "red"

[cmd_duration]
style = "bright-black"

[character]
success_symbol = "[❯](bold bright-green)"   # màu điểm nhấn #7ae4aa / #007d3c
error_symbol = "[❯](bold red)"
```
