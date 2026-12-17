# 参与贡献 · Contributing to Jiuchenggong Ouyang Kai

非常欢迎字体爱好者、书法研究者与开发者参与改进 **九成宫欧楷**！

## 1. 反馈字形问题（最欢迎的贡献方式）
如果您在阅读或排版中发现某个单字存在以下问题，请直接使用 [Glyph Bug Report](.github/ISSUE_TEMPLATE/glyph-bug-report.md) 提交 Issue：
- 笔画粘连、内白糊死（黑坨）
- 细笔断裂或起收笔缺失
- 个别字明显偏粗、偏细、偏大或偏小
- 常用生僻字或出版符号缺字

提交时请尽量注明：**问题汉字 + Unicode 码位 + 出现问题的版本（SongLean / Regular / MingBold / Text）+ 截图**。

## 2. 本地运行校验脚本
提交 Pull Request 前，请确保四套字库的自动化完整性校验全部通过：
```bash
pip install -r scripts/requirements.txt
python3 scripts/verify_fonts.py
```

## 3. 协议约定
- 所有字形修改与补字需遵守 `LICENSE`（SIL OFL 1.1）与 `NOTICE.md`（Arphic PL 1999）相关开源约定。
- 所有构建与校验脚本修改按 MIT 协议开源。
