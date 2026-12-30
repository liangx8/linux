# 1. 基准哈希作为起点
parent=94421c

# 2. 逐个抓取完整文件快照，并注入原始的作者、提交者与时间信息
for c in 9a5272c 298d7c6 e8a4fa8 44c6ed5 00a0e42 49ca701; do
    parent=$(
        GIT_AUTHOR_NAME="$(git log -1 --format=%an "$c")" \
        GIT_AUTHOR_EMAIL="$(git log -1 --format=%ae "$c")" \
        GIT_AUTHOR_DATE="$(git log -1 --format=%aI "$c")" \
        GIT_COMMITTER_NAME="$(git log -1 --format=%cn "$c")" \
        GIT_COMMITTER_EMAIL="$(git log -1 --format=%ce "$c")" \
        GIT_COMMITTER_DATE="$(git log -1 --format=%cI "$c")" \
        git commit-tree "${c}^{tree}" -p "$parent" -F <(git log -1 --format=%B "$c")
    )
done

# 3. 将当前分支指针指向重建后的最新节点
git reset --hard "$parent"
