"""Build the English and Simplified Chinese reading lists with Python 3."""
import argparse
import json
import re
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
SECTIONS = {
    "dynamics": ("Learning executable dynamics", "从观测和规则学习可执行动力学", "A program updates the environment after an action. Many of these methods discover the program by testing candidate rules against experience.", "程序给出动作之后的环境状态。许多方法会反复执行候选规则，与真实交互记录比较，再修订程序。"),
    "symbolic": ("Symbolic planning models", "符号规划模型", "The model encodes action preconditions, effects, or observation rules in a form a planner can query.", "模型把动作的前提、效果或观测规则写成规划器可以查询的形式。"),
    "physics": ("Physical simulation and system identification", "物理仿真与系统辨识", "These papers build or infer executable physical dynamics. The representations range from sparse equations fitted to measurements to simulators reconstructed from video.", "从测量数据中辨识动力学方程，或从视频等输入重建可执行的物理场景。重点是哪些物理量和运动规律能被显式求解。"),
    "environments": ("Building interactive environments", "构建可交互环境", "These systems create or reconstruct scenes, tasks, or playable worlds. In many cases a host engine supplies the dynamics and the generated artifact specifies what can interact.", "这些系统生成或重建场景、任务和可玩的世界。许多方法由已有引擎提供动力学，生成的程序或场景规约决定世界里有哪些对象、可以进行哪些交互。"),
    "visual-rules": ("Rendering interactive world state", "渲染交互世界的状态", "An engine or rule program owns the shared state. A learned renderer turns updates into observations for one or more users.", "引擎或规则程序维护共享状态，学习式渲染器将状态变化转化为一个或多个用户看到的画面。"),
    "visual-scenes": ("Video from executable scenes", "用可执行场景生成视频", "A scene or simulation program specifies geometry, trajectories, or timed events. Follow its output into the video model to see what the program actually controls.", "场景或模拟程序指定几何、轨迹或事件发生的时间。可以沿着程序输出到视频模型的路径，判断哪些画面变化直接受代码控制。"),
    "software-programs": ("Executable software environments", "可执行的软件环境", "Application state and tool behavior live in a runnable environment. Agents can issue new actions and revisit the resulting state.", "应用状态和工具行为由可运行的环境实现。智能体可以发出新的动作，并再次检查由此产生的状态。"),
    "gui": ("Predicting interfaces as code", "用代码预测界面", "The prediction is a renderable description of the next screen. These works evaluate what the user would see after a particular action.", "模型把动作后的界面写成可渲染代码，再将渲染结果与真实屏幕比较。"),
    "execution": ("Modeling program execution", "对程序执行过程建模", "Here the program itself is the environment being modeled. These papers predict outputs, track interpreter states, or use observed traces to train a reasoner.", "这里被建模的环境是程序本身。相关方法预测输出、跟踪解释器状态，或用真实执行轨迹训练推理模型。"),
    "software": ("Learned software environment simulators", "学习式软件环境模拟器", "A learned or prompted model stands in for a browser, terminal, or API and predicts the observation or feedback an action would return.", "用学习模型或提示驱动的模型模拟浏览器、终端或 API，预测一次操作会返回的观测或反馈。"),
    "benchmark": ("Benchmarks and evaluation studies", "基准与评测研究", "Each entry identifies what is actually tested. Benchmarks introduced alongside a method can also be found in that method’s row.", "每条说明都给出具体评测对象。部分基准随方法一起发布，可在对应方法的条目中找到。"),
    "survey": ("Surveys and perspectives", "综述与研究视角", "These reviews use different definitions of a world model. Read their scope statements before comparing taxonomies.", "各综述对世界模型的定义有所不同。比较分类方式时，请先看每篇综述的收录范围。"),
}
ROLES = {"state transitions", "planning operators", "physical dynamics", "scene specification", "visual observations", "interface prediction", "execution traces", "tool responses"}
WORLDS = {"abstract", "physical", "interactive", "software", "program"}
BENCH_LABELS = {
    "abstract": ("Rules and planning", "规则与规划"), "physical": ("Physical simulation", "物理仿真"),
    "interactive": ("Interactive worlds", "交互世界"), "program": ("Program execution", "程序执行"),
    "software": ("Software environments", "软件环境"),
}
ROLE_SECTIONS = {
    "state transitions": "dynamics", "planning operators": "symbolic", "physical dynamics": "physics",
    "scene specification": "environments", "execution traces": "execution", "tool responses": "software",
    "interface prediction": "gui",
}

def section(item):
    if item["kind"] in {"benchmark", "survey"}:
        return item["kind"]
    role, world = item["role"], item["world"]
    if role == "visual observations":
        return "visual-rules" if world == "interactive" else "visual-scenes"
    if world == "software" and role == "state transitions":
        return "software-programs"
    return ROLE_SECTIONS[role]

def validate(catalog):
    date.fromisoformat(catalog["as_of"])
    seen = {"name": set(), "paper": set()}
    for item in catalog["entries"]:
        def require(condition, message):
            if not condition:
                raise ValueError(f"{item.get('name', '?')}: {message}")
        for key in ("name", "title", "date", "paper", "en", "zh", "kind", "world"):
            require(isinstance(item.get(key), str) and item[key].strip(), f"missing {key}")
        for key, known in seen.items():
            normalized = item[key].lower().rstrip("/")
            require(normalized not in known, f"duplicate {key}")
            known.add(normalized)
        stamp = item["date"]
        require(re.fullmatch(r"\d{4}(-\d{2}-\d{2})?", stamp), "use YYYY or YYYY-MM-DD")
        parsed = date.fromisoformat(stamp if len(stamp) > 4 else stamp + "-01-01")
        require(parsed <= date.fromisoformat(catalog["as_of"]), "future date")
        require(item["kind"] in {"method", "benchmark", "survey"}, "unknown kind")
        require(item["world"] in WORLDS, "unknown world")
        if item["kind"] == "method":
            require(item.get("role") in ROLES, "unknown method role")
        for key in ("paper", "repo", "project"):
            if key in item:
                u = urlsplit(item[key])
                require(u.scheme in {"https", "http"} and u.hostname, f"invalid {key} URL")

def escaped(value):
    return value.replace("|", "\\|").replace("\n", " ")

def table(items, lang):
    zh = lang == "zh"
    rows = [
        "| 来源日期 | 论文或项目 | 方法或评测内容 |" if zh else "| Source date | Paper or project | What it models or tests |",
        "| --- | --- | --- |",
    ]
    ordered = sorted(items, key=lambda r: r["name"].casefold())
    ordered.sort(key=lambda r: r["date"], reverse=True)
    for row in ordered:
        label = escaped(row["name"])
        title = escaped(row["title"])
        cell = f"**[{label}]({row['paper']})**"
        if label.casefold() != title.casefold():
            cell += f"<br>{title}"
        resources = []
        if "repo" in row:
            resources.append("[{}]({})".format("仓库" if zh else "Repository", row["repo"]))
        if "project" in row:
            resources.append("[{}]({})".format("项目资源" if zh else "Project resources", row["project"]))
        if resources:
            cell += "<br>" + " · ".join(resources)
        rows.append(f"| {row['date']} | {cell} | {escaped(row[lang])} |")
    return rows

def render(catalog, lang):
    zh = lang == "zh"
    index = 1 if zh else 0
    groups = defaultdict(list)
    kinds = Counter()
    for row in catalog["entries"]:
        groups[section(row)].append(row)
        kinds[row["kind"]] += 1
    text = (ROOT / "scripts" / f"intro.{lang}.md").read_text().strip()
    lines = [text, ""]
    stats = (f"**{kinds['method']} 项方法 · {kinds['benchmark']} 项基准与评测研究 · {kinds['survey']} 篇综述**"
             if zh else f"**{kinds['method']} methods · {kinds['benchmark']} benchmarks and evaluation studies · {kinds['survey']} surveys**")
    lines += [stats + ("　|　整理截至 " if zh else "　|　Curated through ") + catalog["as_of"], "",
              "## 分类索引" if zh else "## Browse the collection", ""]
    for key, labels in SECTIONS.items():
        lines.append(f"- [{labels[index]}](#{key}) ({len(groups[key])})")
    for key, labels in SECTIONS.items():
        lines.extend(["", f'<a id="{key}"></a>', "", f"## {labels[index]}", "", labels[index + 2], ""])
        if key == "benchmark":
            for world, names in BENCH_LABELS.items():
                subset = [r for r in groups[key] if r["world"] == world]
                if subset:
                    lines += [f"### {names[index]}", ""] + table(subset, lang) + [""]
        else:
            lines.extend(table(groups[key], lang))
    lines.extend(["", (ROOT / "scripts" / "citation.md").read_text().strip(), ""])
    return "\n".join(lines)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail if a README is out of date")
    options = parser.parse_args()
    catalog = json.loads((ROOT / "data" / "catalog.json").read_text())
    validate(catalog)
    for lang, filename in (("en", "README.md"), ("zh", "README.zh-CN.md")):
        path = ROOT / filename
        content = render(catalog, lang)
        if options.check:
            if not path.exists() or content != path.read_text():
                raise SystemExit(f"Out of date: {filename}. Run python3 scripts/build.py")
        else:
            path.write_text(content)

if __name__ == "__main__":
    main()
