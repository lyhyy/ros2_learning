# Git 常用指令手册

> 整理自实际学习过程，按用途分组，重复的指令只保留一次。
> 标 ⚠️ 的是**会丢数据或改写历史**的命令，用之前先 `git status` / `git diff` 确认。

---

## 目录

1. [日常五连（背下来就够用）](#1-日常五连背下来就够用)
2. [配置](#2-配置)
3. [SSH 与 GitHub 连接](#3-ssh-与-github-连接)
4. [仓库基础](#4-仓库基础)
5. [查看状态与历史](#5-查看状态与历史)
6. [撤销与后悔药](#6-撤销与后悔药)
7. [分支](#7-分支)
8. [合并与冲突](#8-合并与冲突)
9. [远程仓库](#9-远程仓库)
10. [改写历史](#10-改写历史)
11. [附录](#11-附录)

---

## 1. 日常五连（背下来就够用）

```bash
git pull                       # ① 先拉取远程更新
git status                     # ② 看现在什么状态
git add .                      # ③ 全部改动加入暂存区
git commit -m "说明"            # ④ 存档（拍快照）
git push                       # ⑤ 推送到远程
```

---

## 2. 配置

| 命令 | 作用 |
|---|---|
| `git --version` | 查看 Git 版本 |
| `git config --global user.name "名字"` | 设置提交作者名（会公开显示） |
| `git config --global user.email "邮箱"` | 设置提交邮箱 |
| `git config --global init.defaultBranch main` | 新建仓库默认分支名设为 `main` |
| `git config --global core.editor "nano"` | 设置默认编辑器（可选 `vim`、`code --wait`） |
| `git config --global --list` | 查看所有全局配置 |

> **隐私邮箱**：GitHub 账号设置 → Emails 里能找到，格式为
> `数字ID+用户名@users.noreply.github.com`，用它提交不会暴露真实邮箱。

---

## 3. SSH 与 GitHub 连接

### 3.1 生成密钥

```bash
# 交互式生成（会询问保存路径和密码，推荐新手用这个）
ssh-keygen -t ed25519 -C "你的邮箱"

# 非交互式生成（空密码，一次到位）
ssh-keygen -t ed25519 -C "你的邮箱" -f ~/.ssh/id_ed25519 -N "" -q
```

| 参数 | 含义 |
|---|---|
| `-t ed25519` | 算法类型（比 RSA 更短更安全，GitHub 推荐） |
| `-C "..."` | 备注，只是标签，通常写邮箱 |
| `-f 路径` | 输出文件路径，默认 `~/.ssh/id_ed25519` |
| `-N ""` | 密码短语，`""` 表示不设密码 |
| `-q` | 安静模式，不打印过程 |

### 3.2 查看与验证密钥

```bash
cat ~/.ssh/id_ed25519.pub              # 查看公钥（要贴到 GitHub 的那一行）
ssh-keygen -lf ~/.ssh/id_ed25519.pub   # 查看指纹（和 GitHub 网页上核对用）
ssh-keygen -y -f ~/.ssh/id_ed25519     # 从私钥推导出公钥（验证两者配对）
ssh-keygen -p -f ~/.ssh/id_ed25519     # 给已有密钥补/改密码短语
```

> 私钥 `id_ed25519` **绝不能外传**，权限必须是 `600`。
> 公钥 `id_ed25519.pub` 可以随便公开。

### 3.3 测试连接

```bash
ssh -T git@github.com                            # 标准测试
ssh -T -v git@github.com                         # 带调试信息，排查用
ssh -o StrictHostKeyChecking=accept-new -T git@github.com   # 自动接受主机指纹（脚本用）
```

成功标志：`Hi 用户名! You've successfully authenticated...`

### 3.4 免密使用带密码的密钥

```bash
eval "$(ssh-agent -s)"        # 启动 ssh-agent
ssh-add ~/.ssh/id_ed25519     # 把密钥加进内存，本次登录期间免输密码
```

### 3.5 复制公钥到剪贴板

```bash
xclip -sel c < ~/.ssh/id_ed25519.pub      # 需先 sudo apt install xclip
```

---

## 4. 仓库基础

| 命令 | 作用 |
|---|---|
| `git init` | 把当前目录变成 Git 仓库（创建 `.git/`） |
| `git add 文件` | 把指定文件加入暂存区 |
| `git add .` | 把当前目录所有改动加入暂存区 |
| `git commit -m "说明"` | 把暂存区封存成一个提交 |
| `git commit -m "说明" -a` | 跳过 `add`，直接提交**已跟踪**文件的改动（新文件仍要 `add`） |

---

## 5. 查看状态与历史

| 命令 | 作用 |
|---|---|
| `git status` | 完整状态：哪些已暂存、哪些未跟踪、当前分支 |
| `git status --short` / `-s` | 简版状态，两列格式（见附录 A） |
| `git status -sb` | 简版 + 分支领先/落后信息 |
| `git diff` | 工作区 **vs** 暂存区 |
| `git diff --staged` | 暂存区 **vs** 上次提交（`--cached` 同义） |
| `git diff HEAD` | 工作区 **vs** 上次提交（全部未提交改动） |
| `git log --oneline` | 一行一条的简版历史 |
| `git log --oneline --graph --all` | 带分叉图形的历史（看分支结构必用） |
| `git log -p` | 带每次提交的完整 diff（`q` 退出） |
| `git log --format="%h parents=[%p] %s"` | 自定义格式，看父提交数量（判断合并类型） |
| `git log --format="%an <%ae>"` | 只看作者名和邮箱 |
| `git show HEAD` | 查看最新提交的详情 |
| `git show HEAD~1` | 查看上一条提交（`~n` = 往前 n 个） |
| `git branch -vv` | 查看本地分支及其上游跟踪关系 |

---

## 6. 撤销与后悔药

| 命令 | 影响工作区文件 | 影响暂存区 | 危险 |
|---|---|---|---|
| `git restore 文件` | ✅ 覆盖 | — | ⚠️ 未提交改动永久丢失 |
| `git restore --staged 文件` | ❌ 不动 | ✅ 撤回 | ✅ 安全 |
| `git restore --source=HEAD --staged --worktree 文件` | ✅ 覆盖 | ✅ 清空 | ⚠️ 丢内容 |
| `git restore .` | ✅ 覆盖全部 | — | ⚠️ 丢内容 |

**记忆口诀**

> 不加 `--staged` → 动**文件**（危险）
> 加 `--staged` → 动**暂存区**（安全）

---

## 7. 分支

### 7.1 查看

```bash
git branch          # 本地分支（* 表示当前所在）
git branch -r       # 远程分支
git branch -a       # 全部（本地 + 远程）
git branch -vv      # 带上游跟踪信息和最新提交
```

### 7.2 创建与切换

```bash
git switch 分支名        # 切换分支
git switch -c 新分支名    # 创建并切换（-c = create）
git checkout -b 新分支名  # 老写法，功能相同（了解即可）
```

### 7.3 重命名

```bash
git branch -m 旧名 新名    # 重命名本地分支
```

> Git **没有"重命名远程分支"**的命令，本质是"建新的 + 删旧的"：
> ```bash
> git branch -m 旧名 新名
> git push origin -u 新名
> git push origin --delete 旧名
> ```

### 7.4 删除

```bash
git branch -d 分支名     # 删除已合并的分支（未合并会拒绝，保护你）
git branch -D 分支名     # 强制删除（⚠️ 未合并也删）
```

> 用 squash 合并后，原提交不在主线历史里，`-d` 可能报警告或拒绝，
> 此时确认内容已进主线后可用 `-D`。

---

## 8. 合并与冲突

### 8.1 合并

```bash
git merge 分支名                  # 把"分支名"合并进当前所在分支
git merge 分支名 -m "说明"         # 指定合并提交说明，避免打开编辑器
git merge --no-ff 分支名          # 强制生成合并提交（即使可以快进）
git merge --abort                 # 放弃合并，回到合并前（冲突时的安全绳）
```

**合并方向**：`git merge X` = 把 **X** 合并进 **当前分支**。
想合并到 main，必须先 `git switch main`。

**两种合并方式**

| 类型 | 触发条件 | 结果 |
|---|---|---|
| 快进（Fast-forward） | 当前分支是对方的祖先（自己没新提交） | 指针前移，**不产生新提交** |
| 三方（Three-way） | 双方各有对方没有的提交（出现分叉） | 生成**有两个父提交**的合并提交 |

**合并前预判**

```bash
git log --oneline --graph --all              # 看是一条直线还是 Y 字形
git merge-base --is-ancestor A B             # 退出码 0 表示 A 是 B 的祖先
```

### 8.2 冲突

冲突标记的格式：

```
<<<<<<< HEAD
当前分支的版本
=======
被合并分支的版本
>>>>>>> 分支名
```

**解决流程**

```bash
git status                       # 查看哪些文件冲突（"双方修改"）
nano 冲突文件                     # 编辑：删掉三个标记符，保留想要的内容
git add 冲突文件                  # 标记为已解决（关键步骤）
git commit -m "解决冲突：说明"     # 完成合并
```

**整文件取一边（快捷方式）**

```bash
git checkout --ours 文件       # 整个文件用"当前分支"版本
git checkout --theirs 文件     # 整个文件用"对方分支"版本
```

> `ours` = 你所在的分支，`theirs` = 被合并进来的分支。
> 会丢弃另一边的内容，只在确定时才用。

---

## 9. 远程仓库

### 9.1 克隆与查看

```bash
git clone git@github.com:用户名/仓库.git    # 克隆到本地（SSH 方式）
git clone https://github.com/用户名/仓库.git # HTTPS 方式
git remote -v                              # 查看远程仓库地址
```

> `origin` 是远程仓库的默认**昵称**，指向你 clone 的那个地址。

### 9.2 推送

```bash
git push -u origin main        # 首次推送并建立上游跟踪（-u = --set-upstream）
git push                       # 之后直接推（已建立跟踪）
git push origin 分支名          # 推指定分支
git push --force-with-lease    # ⚠️ 强推（改写远程历史时用，比 --force 安全）
git push origin --delete 分支名 # 删除远程分支
git push origin :分支名         # 同上（冒号=推空=删除）
```

> **`--force-with-lease` vs `--force`**：
> 前者会先确认"远程还是我上次看到的版本"，没被别人改过才覆盖；
> 后者无脑覆盖。**永远优先用带 lease 的**。

### 9.3 拉取

```bash
git pull                 # 拉取并合并远程更新（= fetch + merge）
git fetch --prune        # 只下载不合并，并清理远程已删除分支的本地缓存
git fetch -q origin      # 静默拉取（不输出过程）
```

### 9.4 标签（用于给某个提交做备份/标记）

```bash
git tag 标签名 提交哈希              # 给指定提交打标签
git push origin 标签名               # 把标签推到远程
git tag -d 标签名                    # 删除本地标签
git push origin :refs/tags/标签名    # 删除远程标签（冒号=删除）
```

---

## 10. 改写历史

> ⚠️ **铁律：已经合并进 main、别人可能已拉取过的提交，不要再改写。**
> 个人仓库随便改；协作时先喊一声。

```bash
git commit --amend -m "新说明"                    # 改写最近一次提交的说明
git commit --amend --reset-author --no-edit       # 改写最近一次提交的作者信息
git push --force-with-lease                       # 改写后必须强推
```

> `--amend` 不是"修改"旧提交，而是**新建一个提交替换它**（哈希会变），
> 因为 Git 的提交是不可变的。

---

## 11. 附录

### 附录 A：`git status --short` 两列状态码

```
 XY  文件名
 ││
 │└── Y：工作区 相对 暂存区
 └─── X：暂存区 相对 上次提交
```

| 输出 | 含义 |
|---|---|
| `??` | 未跟踪（Git 还没管这个文件） |
| ` M` | 改了，但没 `add` |
| `M ` | 已 `add`，但没 `commit` |
| `MM` | `add` 之后又继续改了 |
| `A ` | 新文件已暂存 |
| `D ` | 已暂存删除 |
| ` D` | 工作区删了，未暂存 |

### 附录 B：文件的四个区域

```
┌─────────────┐   git add    ┌─────────────┐  git commit  ┌─────────────┐
│   工作区     │ ───────────► │   暂存区     │ ───────────► │  本地仓库    │
│ (你编辑的)   │              │  (待提交)    │              │  (.git)     │
└─────────────┘              └─────────────┘              └─────────────┘
       ▲                                                        │
       │              git restore（撤销）                        │ git push
       └────────────────────────────────────────────────────────┘
                                                                 ▼
                                                        ┌─────────────┐
                                                        │  远程仓库    │
                                                        │  (GitHub)   │
                                                        └─────────────┘
```

### 附录 C：三种合并方式的区别

| 方式 | 历史形态 | 适用场景 |
|---|---|---|
| Merge commit | 保留分支所有提交 + 一个合并提交 | 想保留完整开发过程 |
| Squash and merge | 分支所有提交压成 1 个 | 分支上提交很碎时（推荐） |
| Rebase and merge | 提交逐个接到目标分支末尾，线性历史 | 想要干净直线历史 |

> Squash 合并后，原分支的提交**不是**主线历史的祖先，
> 所以 `git branch -d` 可能报警告或拒绝，确认内容已进主线后可用 `-D`。

### 附录 D：本次实际用到的完整流程

```bash
# 1. 配置身份
git config --global user.name "lyhyy"
git config --global user.email "279485886+lyhyy@users.noreply.github.com"

# 2. 生成 SSH 密钥并贴到 GitHub
ssh-keygen -t ed25519 -C "邮箱"
cat ~/.ssh/id_ed25519.pub
ssh -T git@github.com

# 3. 克隆并首次推送
git clone git@github.com:lyhyy/ros2_learning.git
cd ros2_learning
git add .
git commit -m "初始化：添加 README 与 .gitignore"
git push -u origin main

# 4. 开分支 → 提交 → 推送 → 网页开 PR
git switch -c docs/add-git-notes
git add .
git commit -m "docs: 添加 Git 常用命令笔记"
git push -u origin docs/add-git-notes

# 5. PR 合并后，本地收尾
git switch main
git pull
git branch -d docs/add-git-notes
git fetch --prune

# 6. 修正提交说明
git commit --amend -m "docs: 添加 Git 常用命令笔记 (#1)"
git push --force-with-lease
```
