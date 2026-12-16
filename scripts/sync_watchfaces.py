#!/usr/bin/env python3
"""
华为 WATCH FIT 全系列表盘合集 — 本地工作区 -> GitHub 仓库一键同步脚本
Author: wueiiang

用法：
  1. 仅从各开发工作区同步最新表盘/海报/说明文档到本仓库：
       python scripts/sync_watchfaces.py
  2. 同步后自动 git add / commit / push 到 GitHub：
       python scripts/sync_watchfaces.py --push -m "feat: 更新表盘"
"""
from __future__ import annotations

import argparse
import glob
import os
import shutil
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
GIT_CANDIDATES = [
    shutil.which("git"),
    r"D:\AI-Shared\Tools\git\cmd\git.exe",
    r"C:\Program Files\Git\cmd\git.exe",
]

# 源工作区路径配置（如新增表盘项目，可在此追加同步规则）
SOURCES = {
    "nothing": Path(r"D:\Workspaces\fit3-nothing-watchface-handoff"),
    "designer": Path(r"D:\Workspaces\fit3-designer-watchfaces"),
    "bubble_sweep": Path(r"D:\Workspaces\fit3-bubble-sweep"),
    "replica": Path(r"D:\Workspaces\fit3-replica-watchfaces"),
    "quartet": Path(r"D:\Workspaces\fit3-quartet-replicas"),
    "guide_txt": Path(r"D:\download\使用与安装说明_华为Fit系列全系表盘_by_wueiiang.txt"),
}


def copy_file(src: Path, dst: Path) -> bool:
    if not src.exists():
        print(f"  [SKIP] 源文件不存在: {src}")
        return False
    dst.parent.mkdir(parents=True, exist_ok=True)
    if dst.exists() and dst.stat().st_size == src.stat().st_size and int(dst.stat().st_mtime) == int(src.stat().st_mtime):
        return False
    shutil.copy2(src, dst)
    return True


def sync_all() -> tuple[int, int]:
    copied = 0
    wf = REPO_ROOT / "watchfaces"
    pv = REPO_ROOT / "previews"

    # 01 Nothing 风格（4款×4色 Fit3/GT/Watch5 + 4款 Fit2）+ MegaDot（3色×4机型）= 64 包
    nothing_root = SOURCES["nothing"]
    if nothing_root.exists():
        for src_dir, dst_sub in [
            ("dist_hwt", "Fit3_Fit4"),
            ("dist_hwt_fit2", "Fit2"),
            ("dist_hwt_gt", "GT_Series"),
            ("dist_hwt_watch5", "Watch5_Watch6"),
        ]:
            base_dir = nothing_root / src_dir
            if base_dir.exists():
                for p in sorted(base_dir.rglob("*.hwt")):
                    if copy_file(p, wf / "01_Nothing风格表盘合集_5款" / dst_sub / p.name):
                        copied += 1
        if copy_file(
            nothing_root / "dist_hwt_gt_sim" / "qa_nothing_4protos_gt.png",
            pv / "01_预览_Nothing风格圆表GT_Watch5_4款.png",
        ):
            copied += 1

    designer_root = SOURCES["designer"]
    if designer_root.exists():
        # MegaDot 归入 01_Nothing风格表盘合集_5款（含 Fit3/4、Fit2、GT圆表、Watch 5/6）
        for model_dir, sub in [
            ("dist_hwt", "Fit3_Fit4"),
            ("dist_hwt_fit2", "Fit2"),
            ("dist_hwt_gt", "GT_Series"),
            ("dist_hwt_watch5", "Watch5_Watch6"),
        ]:
            base = designer_root / model_dir
            if not base.exists():
                continue
            for p in sorted(base.rglob("MegaDot*.hwt")):
                if copy_file(p, wf / "01_Nothing风格表盘合集_5款" / sub / p.name):
                    copied += 1
        if copy_file(
            designer_root / "dist_hwt_gt_sim" / "qa_megadot_3colors_round.png",
            pv / "01_预览_MegaDot辉光点阵圆表GT_Watch5_3色.png",
        ):
            copied += 1

        for model_dir, sub in [("dist_hwt", "Fit3_Fit4"), ("dist_hwt_fit2", "Fit2")]:
            base = designer_root / model_dir

            mapping = [
                ("ScanTall*", "02_全屏竖纹极简_ScanTall"),
                ("Flux*", "03_苹果流体双色_FluxSplit"),
                ("Ultra*", "04_苹果Ultra模块化_UltraModular"),
                ("Nike*", "05_竞速斜体运动_NikeCompact"),
                ("AppDock*", "06_全能快捷六圆钮_AppDock"),
            ]
            for pat, folder_name in mapping:
                for p in sorted(base.rglob(f"{pat}.hwt")):
                    if copy_file(p, wf / folder_name / sub / p.name):
                        copied += 1

        # 01~06 宣传海报
        for p in sorted((designer_root / "promo_posters").glob("*.png")):
            if copy_file(p, pv / p.name):
                copied += 1

    # 09 胖胖数字扫秒（BubbleSweep · Fit 3/4 + GT圆表 + Watch 5/6）
    bs_root = SOURCES["bubble_sweep"]
    if bs_root.exists():
        for fname, sub in [
            ("BubbleSweep_ExactCurved_Fit3.hwt", "Fit3_Fit4"),
            ("BubbleSweep_Safe_Fit3.hwt", "Fit3_Fit4"),
            ("BubbleSweep_ExactCurved_GT.hwt", "GT_Series"),
            ("BubbleSweep_Safe_GT.hwt", "GT_Series"),
            ("BubbleSweep_ExactCurved_Watch5.hwt", "Watch5_Watch6"),
            ("BubbleSweep_Safe_Watch5.hwt", "Watch5_Watch6"),
        ]:
            if copy_file(bs_root / "dist" / fname, wf / "09_胖胖数字扫秒_BubbleSweep" / sub / fname):
                copied += 1
        if copy_file(bs_root / "diag" / "qa_round_bubblesweep.png", pv / "09_预览_胖胖数字扫秒圆表GT_Watch5.png"):
            copied += 1
        for src_name, dst_name in [
            ("封面_竖版3比4_华为Fit系列_胖胖数字扫秒表盘.png", "09_封面_竖版3比4_胖胖数字扫秒表盘.png"),
            ("封面_横版4比3_华为Fit系列_胖胖数字扫秒表盘.png", "09_封面_横版4比3_胖胖数字扫秒表盘.png"),
        ]:
            if copy_file(bs_root / "promo" / src_name, pv / dst_name):
                copied += 1

    # 10 经典复刻合集（8款13色 × 双机型 = 26 包）
    rep_root = SOURCES["replica"]
    if rep_root.exists():
        for p in sorted((rep_root / "dist_hwt").glob("*.hwt")):
            if copy_file(p, wf / "10_经典复刻合集_8款26包" / "Fit3_Fit4" / p.name):
                copied += 1
        for p in sorted((rep_root / "dist_hwt_fit2").glob("*.hwt")):
            if copy_file(p, wf / "10_经典复刻合集_8款26包" / "Fit2" / p.name):
                copied += 1
        rep_txt = rep_root / "dist_release" / "使用与安装说明_华为Fit系列复刻8款26包_by_wueiiang.txt"
        if copy_file(rep_txt, wf / "10_经典复刻合集_8款26包" / rep_txt.name):
            copied += 1

    # 11~14 四款精选复刻（战术罗盘黑白6Hz扫秒 / 歪斜叠字4色 / 佳明点阵战术 / 苹果液态玻璃 = 8 包）
    q_root = SOURCES["quartet"]
    if q_root.exists():
        q_map = [
            ("TacticalDial_Light_Fit3.hwt", "11_战术罗盘扫秒_TacticalDial"),
            ("TacticalDial_Dark_Fit3.hwt", "11_战术罗盘扫秒_TacticalDial"),
            ("KineticDuo_Fit3.hwt", "12_红粉潮酷叠字_KineticDuo"),
            ("KineticDuo_Cyber_Fit3.hwt", "12_红粉潮酷叠字_KineticDuo"),
            ("KineticDuo_Sunset_Fit3.hwt", "12_红粉潮酷叠字_KineticDuo"),
            ("KineticDuo_Violet_Fit3.hwt", "12_红粉潮酷叠字_KineticDuo"),
            ("TacticalLCD_Fit3.hwt", "13_佳明点阵战术_TacticalLCD"),
            ("LiquidGlass_Fit3.hwt", "14_苹果液态玻璃_LiquidGlass"),
            ("ElPrimero30Hz_Fit3.hwt", "15_高频陀飞轮30Hz_ElPrimero30Hz"),
            ("SweepLab_A_AngleTest_Fit3.hwt", "99_扫秒帧率实验包_SweepLab"),
            ("SweepLab_C_30vs60Hz_Fit3.hwt", "99_扫秒帧率实验包_SweepLab"),
        ]
        for fname, folder_name in q_map:
            if copy_file(q_root / "dist" / fname, wf / folder_name / "Fit3_Fit4" / fname):
                copied += 1
        if copy_file(q_root / "diag" / "qa_normal_all5.png", pv / "11_预览总览_四款精选复刻5版.png"):
            copied += 1
        if copy_file(q_root / "diag" / "qa_aod_all5.png", pv / "11_预览总览_四款精选复刻AOD息屏.png"):
            copied += 1
        if copy_file(q_root / "diag" / "qa_30hz_flagship.png", pv / "15_预览总览_12Hz与30Hz高频扫秒升级.png"):
            copied += 1
        if copy_file(q_root / "diag" / "15_预览_高频陀飞轮30Hz_ElPrimero30Hz.png", pv / "15_预览_高频陀飞轮30Hz_ElPrimero30Hz.png"):
            copied += 1
        if copy_file(q_root / "diag" / "qa_kinetic_4colors.png", pv / "12_预览总览_歪斜叠字四色合集.png"):
            copied += 1
        for p_name in [
            "11_预览_战术罗盘白_TacticalDial_Light.png",
            "11_预览_战术罗盘黑_TacticalDial_Dark.png",
            "12_预览_红粉潮酷叠字_KineticDuo.png",
            "12_预览_赛博青绿叠字_KineticDuo_Cyber.png",
            "12_预览_落日橙金叠字_KineticDuo_Sunset.png",
            "12_预览_电光紫蓝叠字_KineticDuo_Violet.png",
            "13_预览_佳明点阵战术_TacticalLCD.png",
            "14_预览_苹果液态玻璃_LiquidGlass.png",
        ]:
            if copy_file(q_root / "diag" / p_name, pv / p_name):
                copied += 1

    # 顶层最新使用与安装说明
    if SOURCES["guide_txt"].exists():
        if copy_file(SOURCES["guide_txt"], REPO_ROOT / SOURCES["guide_txt"].name):
            copied += 1

    total_hwt = len(list(wf.rglob("*.hwt")))
    return copied, total_hwt


def find_git() -> str:
    for c in GIT_CANDIDATES:
        if c and Path(c).exists():
            return c
    raise FileNotFoundError("未找到 git.exe，请检查 D:\\AI-Shared\\Tools\\git\\cmd\\git.exe 或 PATH")


def git_push(message: str) -> None:
    git = find_git()
    env = os.environ.copy()
    gh_bin = r"D:\AI-Shared\Tools\gh\bin"
    git_cmd = r"D:\AI-Shared\Tools\git\cmd"
    env["PATH"] = f"{git_cmd};{gh_bin};{env.get('PATH', '')}"

    def run(args: list[str], check: bool = True) -> subprocess.CompletedProcess:
        print(f"$ git {' '.join(args)}")
        return subprocess.run([git, *args], cwd=REPO_ROOT, env=env, check=check)

    run(["add", "-A"])
    diff = subprocess.run([git, "diff", "--cached", "--quiet"], cwd=REPO_ROOT, env=env)
    if diff.returncode == 0:
        print("[INFO] 仓库无新增或修改文件，无需提交。")
        return
    run(["commit", "-m", message])
    run(["push", "origin", "main"])
    print("[OK] 已成功同步并推送到 GitHub！")


def main() -> None:
    parser = argparse.ArgumentParser(description="同步本地表盘工作区到 GitHub 仓库")
    parser.add_argument("--push", action="store_true", help="同步完成后自动 git commit & push")
    parser.add_argument("-m", "--message", default="chore: sync watchfaces and docs", help="Git 提交说明")
    args = parser.parse_args()

    copied, total_hwt = sync_all()
    print(f"[SYNC] 完成文件同步：本次新增/更新 {copied} 个文件，仓库当前共收录 {total_hwt} 个 .hwt 表盘。")
    if args.push:
        git_push(args.message)


if __name__ == "__main__":
    main()
