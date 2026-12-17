# dashboard-template

Skill dựng dashboard HTML tiếng Việt (đơn vị tỷ đồng) cho người ra quyết định. Claude chọn block chart theo câu hỏi kinh doanh, viết spec JSON, rồi `scripts/build_dashboard.py` build ra một file HTML có nhúng sẵn ECharts 6.1.0, nên mở được không cần mạng. Giao diện tông kem ấm, pastel, không viền, có chế độ Tự động/Sáng/Tối.

- `SKILL.md`: quy trình cho Claude
- `references/`: thư viện block, rule chart (Chartosaur), cách thêm chart mới
- `examples/`: spec mẫu

Cài cho Claude Code: chép thư mục này vào `~/.claude/skills/dashboard-template/`.

Build thử:
```
python scripts/build_dashboard.py examples/loi-nhuan-the-tin-dung.json -o demo.html
```

ECharts phát hành theo giấy phép Apache 2.0 (`assets/echarts-LICENSE.txt`).
