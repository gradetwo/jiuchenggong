# 九成宫欧楷 · Jiuchenggong Ouyang Kai

<p align="center">
  <strong>以唐代欧阳询《九成宫醴泉铭》宋拓本为骨、融合现代矢量雕刻与光学均一化工艺的开源中文楷书字库家族</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Version-v8.4.0-2d6a4f?style=flat-square" alt="Version" />
  <img src="https://img.shields.io/badge/Glyphs-12%2C222-1d3557?style=flat-square" alt="Glyphs" />
  <img src="https://img.shields.io/badge/Weights-4%20Editions%20(300%20%2F%20400%20%2F%20700%20%2F%20Text)-8d3b2b?style=flat-square" alt="Weights" />
  <img src="https://img.shields.io/badge/Formats-TTF%20%2B%20WOFF2-4a4e69?style=flat-square" alt="Formats" />
  <img src="https://img.shields.io/badge/License-OFL--1.1%20%2F%20Arphic%20PL%20%2F%20MIT-52796f?style=flat-square" alt="License" />
</p>

<p align="center">
  <a href="README_EN.md">English Documentation</a> ·
  <a href="#快速安装与使用">快速使用</a> ·
  <a href="#全套字体家族一览">字体家族</a> ·
  <a href="#opentype-高级排版特性">OpenType 特性</a> ·
  <a href="#开源协议与版权溯源">开源协议</a>
</p>

---

## 视觉样张预览

### 全库笔宽均一化与细节验证（宋拓瘦峭 / 标准常规 / 明清厚重）
![V8.4 全库笔宽均一化验证](docs/images/V8_4_Release_Polish_Proof.png)

### 竖排古籍全篇实测 · 范仲淹《岳阳楼记》

| 宋拓瘦峭（Light 300） | 标准常规（Regular 400） |
| :---: | :---: |
| ![宋拓瘦峭版岳阳楼记](docs/images/Yueyanglouji_V8_SongLean.png) | ![标准常规版岳阳楼记](docs/images/Yueyanglouji_V8_Regular.png) |

| 明清厚重（Bold 700） | 正文小字光学版（Text 400 · 现代横排书页） |
| :---: | :---: |
| ![明清厚重版岳阳楼记](docs/images/Yueyanglouji_V8_MingBold.png) | ![正文光学版岳阳楼记](docs/images/Yueyanglouji_V8_Text_BookPage.png) |

---

## 全套字体家族一览

本家族共包含 **4 套独立精修字库**，均同时提供桌面端 **TrueType (`.ttf`)** 与网页端 **WOFF2 (`.woff2`)**，每套含 **12,222 个字形**（覆盖 GB2312 / 常用简繁 / 2,450+ 生僻人名地名扩展汉字及完整现代出版标点符号）：

| 版本 | 字重 | 下载 | 适用场景 |
| :--- | :---: | :---: | :--- |
| **SongLean**（宋拓瘦峭） | `300` | [TTF](fonts/ttf/JiuchenggongOuyangKai_V8_SongLean.ttf) · [WOFF2](fonts/woff2/JiuchenggongOuyangKai_V8_SongLean.woff2) | 碑帖原味、诗文标题、艺术排版 |
| **Regular**（标准常规） | `400` | [TTF](fonts/ttf/JiuchenggongOuyangKai_V8_Regular.ttf) · [WOFF2](fonts/woff2/JiuchenggongOuyangKai_V8_Regular.woff2) | 通用正文、电子书与网页排版 |
| **MingBold**（明清厚重） | `700` | [TTF](fonts/ttf/JiuchenggongOuyangKai_V8_MingBold.ttf) · [WOFF2](fonts/woff2/JiuchenggongOuyangKai_V8_MingBold.woff2) | 醒目标题、匾额海报、加重强调 |
| **Text**（正文光学） | `400` | [TTF](fonts/ttf/JiuchenggongOuyangKai_V8_Text.ttf) · [WOFF2](fonts/woff2/JiuchenggongOuyangKai_V8_Text.woff2) | 小字号长文阅读、高屏显清晰度 |

---

## 核心技术特性

- **宋拓真迹基因提取**：对故宫博物院藏唐欧阳询《九成宫醴泉铭》宋拓本 1,097 字进行骨架与笔端实证统计，提取起笔、收笔与折角 2D 笔端原型并融入全库矢量雕刻。
- **12 类欧楷笔型与结构避让**：细化主笔长横「覆舟势」、悬针竖、垂露竖、戈钩、卧钩、竖弯钩、四点底呼应及左右偏旁穿插避让，内置 6 个精审无孔真迹偏旁（`亻、扌、木、土、王、礻`）与 56 个精审碑刻真迹原字。
- **单字笔宽自适应归一化（V8.4）**：逐字测量原始中位笔宽并向光学目标收敛，消除疏密字之间的墨色跳变（明版《岳阳楼记》全篇中位笔宽标准差低至 `0.21`），整页灰度平齐。
- **零空洞实心笔画与零断笔保障**：全库采用逐笔 `skia-pathops` 布尔并集 + 微孔去噪（保留全部真实精细内白，清除石碑噪点），并为细体设置防夹断下限保护。
- **严格统一字面框**：对主字集、2,450 扩展生僻字及碑刻原字执行统一光学字面与重心校准，相邻字大小协调稳定。

---

## OpenType 高级排版特性

| 特性标签 | 名称 | 功能说明 |
| :---: | :--- | :--- |
| `calt` / `salt` / `aalt` | 上下文与样式异体 | 对「之、不、而、以、于、也、矣、其、则、者、然、一」等高频文言字自动轮换微调异体，避免同字连排机械重复 |
| `vert` / `vhal` / `vpal` | 竖排标点与竖排挤压 | 完整支持古籍竖排（`writing-mode: vertical-rl`），自动旋转书名号、括号、破折号并收紧竖排标点间距 |
| `halt` / `palt` / `kern` | 横排标点挤压与字距 | 连续标点自动光学挤压，消除句末与引号间过大空白 |
| `ss01` | 样式集 01（居中标点） | 一键切换港台/古籍居中式句读标点 |
| `tnum` / `pnum` | 等宽/比例数字 | 表格与年份数据可切换等宽毛笔数字 |

---

## 快速安装与使用

### 1. 桌面端安装（macOS / Windows / Linux）
下载 `fonts/ttf/` 目录下的 `.ttf` 文件，双击安装即可在 Word、Figma、Photoshop、InDesign、LaTeX（XeLaTeX / LuaLaTeX）中使用，中文字体名显示为 **「九成宫欧楷V8」**（英文字体名：`Jiuchenggong Ouyang Kai V8`）。

### 2. 网页端使用（WOFF2 + CSS）
直接引入仓库自带样式表 `css/jiuchenggong-ouyang-kai.css`，或复制下方片段：

```css
@import url("./css/jiuchenggong-ouyang-kai.css");

body {
  font-family: "Jiuchenggong Ouyang Kai V8 Text", "Jiuchenggong Ouyang Kai V8", serif;
  font-feature-settings: "calt" 1, "palt" 1;
}

h1 {
  font-family: "Jiuchenggong Ouyang Kai V8", serif;
  font-weight: 700; /* 自动调用明清厚重 MingBold */
}

.vertical-scroll {
  font-family: "Jiuchenggong Ouyang Kai V8", serif;
  font-weight: 300; /* 自动调用宋拓瘦峭 SongLean */
  writing-mode: vertical-rl;
  font-feature-settings: "vert" 1, "vpal" 1, "calt" 1;
}
```

### 3. 本地交互预览页（支持 GitHub Pages）
直接用浏览器打开 `demo/index.html`（或在 GitHub 仓库 Settings → Pages 中开启部署），即可在线试写、切换四套字重、横竖排切换与 OpenType 特性实时预览。

### 4. 本地校验字库完整性
```bash
pip install -r scripts/requirements.txt
python3 scripts/verify_fonts.py
```

---

## 开源协议与版权溯源

本项目由多份开源/公有领域上游资源融合构建，**可免费用于个人与商业排版、出版及网页嵌入**，分发或二次修改时请同时遵守以下上游协议条款（详见 [LICENSE](LICENSE) 与 [NOTICE.md](NOTICE.md)）：

- **字库发行主协议**：[SIL Open Font License 1.1 (OFL-1.1)](licenses/OFL-1.1.txt)
- **基础 9,574 汉字矢量轮廓**：源自 [MakeMeAHanzi](https://github.com/skishore/makemeahanzi)（`graphics.txt`），遵循 [Arphic Public License 1999](licenses/ARPHICPL.txt)（文鼎公众授权书）
- **扩展 2,450 汉字及现代符号/拉丁字符**：源自 [Noto Serif CJK](https://github.com/notofonts/noto-cjk)，遵循 [SIL Open Font License 1.1](licenses/OFL-1.1.txt)
- **《九成宫醴泉铭》宋拓本参考图像**：故宫博物院藏本（Wikimedia Commons），属于 **Public Domain（公有领域）**
- **本仓库 Python 构建脚本、校验工具与演示网页**：遵循 [MIT License](licenses/MIT.txt)

---

## 参与贡献

欢迎通过 [Issues](.github/ISSUE_TEMPLATE/glyph-bug-report.md) 反馈任何单字缺陷（如黑坨、断笔、字重突兀、缺字或排版对齐问题），详见 [CONTRIBUTING.md](CONTRIBUTING.md)。

> **协议一句话**：SIL Open Font License 1.1。嵌入 app 免授权，商用亦可，保留版权声明与 LICENSE 即可，字体本身不得单独出售。改字体再分发须仍用 OFL，且不得使用保留字体名「Jiuchenggong Ouyang Kai / 九成宫欧楷」。只用不改，你的 app 代码协议不受影响。
