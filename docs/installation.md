# 安装与验证 · Installation

[中文首页](../README.md) · [English](../README_EN.md)

## Codex

下载并解压源码，打开含有 README 的目录。将整个 `research-paper-skill` 文件夹放在目标项目的 `.agents/skills/` 中。个人使用时也可放在用户目录的 `.agents/skills/` 中，选择一种方式即可。先检查已有同名文件夹，避免覆盖本地修改。详见 [OpenAI skills guide](https://developers.openai.com/codex/skills/)。

For a per-user installation, open the extracted project root and run one of the commands below. Keep the full directory structure. Skip installation if you already have a local copy and want to compare changes first.

### macOS 或 Linux

```sh
dest="$HOME/.agents/skills/research-paper-skill"
if [ -e "$dest" ]; then
  echo "Existing installation found. Compare files before updating."
else
  mkdir -p "$HOME/.agents/skills" && cp -R research-paper-skill "$dest"
fi
```

### Windows PowerShell

```powershell
$skills = Join-Path $HOME ".agents/skills"
$dest = Join-Path $skills "research-paper-skill"
if (Test-Path -LiteralPath $dest) {
    Write-Output "Existing installation found. Compare files before updating."
} else {
    New-Item -ItemType Directory -Force -Path $skills | Out-Null
    Copy-Item -LiteralPath ".\research-paper-skill" -Destination $dest -Recurse
}
```

## ChatGPT 与其他客户端

若账户提供技能上传，在网页端的 Plugins 中打开 Skills，选择 Add 和 Upload from your computer。按界面支持的格式提交技能目录及其内容。若要求 ZIP，先将 `research-paper-skill` 目录单独压缩。请检查客户端要求的目录层级。项目源码包还包含测试和使用文档，不能等同于客户端插件包。可用性以账户权限和 [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) 为准。

If your client supports skill imports, use the [skill directory](../research-paper-skill/) in the format it expects. Other clients can read [SKILL.md](../research-paper-skill/SKILL.md) and the relevant reference files as plain instructions. A full repository archive and an installable plugin are different formats.

## 验证 · Verify

附上[示例稿](../examples/manuscript.md)，选择技能并发送以下提示。

```text
Use $research-paper-skill to audit only the accuracy claims in Table 1.
Leave files unchanged and give the combined gain and interaction in percentage points.
```

应分别得到 6 和 3 个百分点。若只有入口能读取，检查子目录 `references` 和 `scripts` 是否完整。要卸载本地副本，请将该技能目录移出技能搜索路径。

The expected results are 6 and 3 percentage points. To run local checks from the project root with Python 3.9 or later, use `python3 -m unittest discover -s tests -v`. Windows users can substitute `py -3` for `python3`.
