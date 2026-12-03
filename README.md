# CS408 知识树与习题自测

面向计算机考研学生的静态学习工具：用知识树定位内容，用逐层折叠的题目、答案与解析进行自测。

四科包括数据结构、计算机组成原理、操作系统和计算机网络，共 371 个可记录知识点。目录和页码参考 2027 版王道教材；这是独立学习辅助项目，与教材作者、出版方无隶属关系，不是官方考纲或完整题库。

## 快速使用

下载项目后打开 `site/index.html`，无需安装依赖。也可以运行 `python -m http.server 8000 --directory site`，然后访问 `http://localhost:8000`。

- 知识树：章节导航、搜索、学习状态、个人笔记、进度导出与导入。
- 本地教材：在各科页面选择自己的 PDF；浏览器只在本机读取，不上传。刷新或切换科目后需要重新选择。
- 习题自测：题目 → 答案 → 解析逐层展开；收起答案同时关闭解析；支持只看答案、隐藏解析、科目与题号筛选。
- 公开版附四道原创示例，每科一道，用于展示交互，不包含教材扫描题库。

进度保存在当前浏览器中，请定期导出。切换浏览器、网页地址或清除站点数据可能导致原进度不可见。PDF 页码适用于对应版本；某些阅读器忽略跳页参数时，请按显示的页码手动定位。

## 发布到 GitHub Pages

1. 在 GitHub 新建公开仓库，例如 `cs408-study-tree`。
2. 上传本项目目录内的文件（包含 `.github`），不要上传上一级学习资料目录。
3. 在仓库 **Settings → Pages → Build and deployment → Source** 选择 **GitHub Actions**。
4. 在 **Actions → Deploy study site → Run workflow** 运行发布；以后推送到 `main` 会自动重新发布。
5. 成功后在该工作流的 deployment 或 Settings → Pages 查看网站地址。通常为 `https://用户名.github.io/cs408-study-tree/`。

若用 Git 命令，请先在自己的电脑完成 GitHub 登录，再运行：

```sh
git init -b main
git add .
git commit -m "Initial open-source study tools"
git remote add origin https://github.com/YOUR_USERNAME/cs408-study-tree.git
git push -u origin main
```

将 `YOUR_USERNAME` 改成自己的用户名。不要在聊天、代码或 README 中填写访问令牌。

官方说明：[GitHub Pages 自定义工作流](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages)。

## 修改与构建

项目不依赖 npm 或第三方 Python 包，使用 Python 3：

```sh
python build.py
python check.py
```

- `data/ds.json`、`co.json`、`os.json`、`net.json`：目录、页码、学习提示。
- `data/practice.json`：原创练习，按科目和小节组织。
- `templates/`：知识树与习题页面模板。
- `site/`：可直接打开和部署的成品。
- `.github/workflows/pages.yml`：构建、检查、部署。

增加练习时参考 `data/practice.json`，每题使用唯一 `id`、小节内的 `number`、题型 `group`（`choice` 或 `written`）、检索字段 `search`，以及 `question`、`answer`、`explanation` 三组内容。纯文本内容形如 `[{"text":"内容"}]`；换行写成 JSON 的 `\n`。文本按普通文本展示，不执行 HTML。

扫描图也受模板支持，形如 `[{"src":"assets/example.jpg"}]`，路径相对于 `site/practice/index.html`。仅在确认图片有公开再分发授权后，才调整 `.gitignore` 添加该图片；不要把个人教材扫描包加入公开仓库。

## 内容与许可

代码、项目自行编写的学习提示、原创示例采用 [MIT License](LICENSE)。目录索引中的教材名称、章节标题、页码用于参考定位，相关第三方权利不由本项目授予。PDF、教材扫描图、原书题干与解析不随公开项目分发。拥有书籍副本不等于获得公开再分发许可。

个人教材、扫描题库、提取缓存和个人笔记应留在本地。`.gitignore` 是辅助措施，提交前仍应检查文件列表。

欢迎通过 Issue 报告页码错误、交互问题与知识点遗漏；贡献习题请提交原创内容或说明授权来源，参见 [贡献说明](CONTRIBUTING.md)。
