# ============================================================
# 班级足球联赛积分榜生成器（第 1 版）
# 思路：比赛结果(数据) → 统计积分(处理) → 排名(排序) → 打印(输出)
# ============================================================

# ---------- 第 1 部分：数据 ----------
# 每场比赛用 4 个值记录：(主队, 客队, 主队进球, 客队进球)
# 以后有新比赛，照着格式加一行就行
matches = [
    ("一班", "二班", 2, 1),
    ("三班", "四班", 0, 0),
    ("一班", "三班", 3, 2),
    ("二班", "四班", 1, 1),
    ("一班", "四班", 2, 0),
    ("二班", "三班", 1, 2),
]

# ---------- 第 2 部分：统计积分 ----------
# table 是一个"字典"：用队名查找该队的所有统计数据
table = {}


def get_team(name):
    """如果某队第一次出现，先给 ta 建立一份初始统计"""
    if name not in table:
        table[name] = {
            "场次": 0, "胜": 0, "平": 0, "负": 0,
            "进球": 0, "失球": 0, "积分": 0,
        }
    return table[name]


for 主队, 客队, 主队进球, 客队进球 in matches:   # 逐场遍历比赛
    h = get_team(主队)
    a = get_team(客队)
    h["场次"] += 1
    a["场次"] += 1
    h["进球"] += 主队进球
    h["失球"] += 客队进球
    a["进球"] += 客队进球
    a["失球"] += 主队进球
    if 主队进球 > 客队进球:          # 主队胜：胜者得 3 分
        h["胜"] += 1
        h["积分"] += 3
        a["负"] += 1
    elif 主队进球 < 客队进球:        # 客队胜
        a["胜"] += 1
        a["积分"] += 3
        h["负"] += 1
    else:                            # 平局：各得 1 分
        h["平"] += 1
        a["平"] += 1
        h["积分"] += 1
        a["积分"] += 1

# ---------- 第 3 部分：排序 ----------
# 排名规则：积分从高到低；积分相同比净胜球；再同比进球数
def sort_key(item):
    s = item[1]                       # item 形如 ("一班", {统计...})
    净胜球 = s["进球"] - s["失球"]
    return (-s["积分"], -净胜球, -s["进球"])   # 加负号 = 从高到低排


teams = sorted(table.items(), key=sort_key)

# ---------- 第 4 部分：打印积分榜 ----------
def display_width(text):
    """计算文字的显示宽度：中文占 2 格，数字字母占 1 格（为了对齐）"""
    return sum(2 if "\u4e00" <= ch <= "\u9fff" else 1 for ch in str(text))


def pad(text, total):
    """把文字补足到指定宽度（后面补空格）"""
    return str(text) + " " * (total - display_width(text))


表头 = ["名次", "球队", "场次", "胜", "平", "负", "进球", "失球", "净胜球", "积分"]
列宽 = [8, 10, 8, 6, 6, 6, 8, 8, 10, 8]

print("\n🏆 东方小学班级足球联赛积分榜\n")
print("".join(pad(h, w) for h, w in zip(表头, 列宽)))
print("-" * sum(列宽))
for 名次, (队名, s) in enumerate(teams, start=1):
    净胜球 = s["进球"] - s["失球"]
    一行 = [名次, 队名, s["场次"], s["胜"], s["平"], s["负"],
            s["进球"], s["失球"], 净胜球, s["积分"]]
    print("".join(pad(v, w) for v, w in zip(一行, 列宽)))
print("\n积分规则：胜 3 分，平 1 分，负 0 分")

# ---------- 第 5 部分：生成网页版积分榜 ----------
# HTML 就是网页的"源代码"，浏览器读懂它就能画出漂亮的表格
表格行 = ""
for 名次, (队名, s) in enumerate(teams, start=1):
    净胜球 = s["进球"] - s["失球"]
    样式 = ' class="冠军"' if 名次 == 1 else ""
    表格行 += (f"      <tr{样式}><td>{名次}</td><td>{队名}</td>"
               f"<td>{s['场次']}</td><td>{s['胜']}</td><td>{s['平']}</td><td>{s['负']}</td>"
               f"<td>{s['进球']}</td><td>{s['失球']}</td><td>{净胜球}</td>"
               f"<td><b>{s['积分']}</b></td></tr>\n")

网页 = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<title>东方小学班级足球联赛积分榜</title>
<style>
  body {{ font-family: -apple-system, "PingFang SC", sans-serif;
         background: #f5f6f8; text-align: center; padding: 40px 16px; }}
  h1 {{ color: #c8102e; margin-bottom: 4px; }}
  .副标题 {{ color: #888; }}
  table {{ margin: 28px auto; border-collapse: collapse; background: #fff;
           box-shadow: 0 2px 10px rgba(0,0,0,.08); }}
  th {{ background: #1d7d37; color: #fff; padding: 10px 16px; }}
  td {{ padding: 9px 16px; border-bottom: 1px solid #eee; }}
  tr.冠军 td {{ background: #fff3d6; }}
  .说明 {{ color: #999; font-size: 13px; }}
</style>
</head>
<body>
  <h1>🏆 东方小学班级足球联赛积分榜</h1>
  <p class="副标题">「红色＋足球」双轨育人 · 班级联赛</p>
  <table>
    <tr><th>名次</th><th>球队</th><th>场次</th><th>胜</th><th>平</th><th>负</th>
        <th>进球</th><th>失球</th><th>净胜球</th><th>积分</th></tr>
{表格行}  </table>
  <p class="说明">积分规则：胜 3 分，平 1 分，负 0 分 · 本页面由 Python 自动生成</p>
</body>
</html>"""

with open("standings.html", "w", encoding="utf-8") as 文件:
    文件.write(网页)
print("\n✅ 网页版积分榜已生成：standings.html")
