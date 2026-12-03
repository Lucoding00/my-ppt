# -*- coding: utf-8 -*-
"""候选流水线：契约 → 渲染 → 自检 → 评审册。

    python -m tools.candidates.build            # 全部候选
    python -m tools.candidates.build C70 L19    # 只重建指定候选

契约放在 examples/candidates/{components,layouts}/*.yaml，产物写到 out/candidates/。
候选阶段只新增本目录与 examples/candidates/，不改正式 CSS、Prompt 和校验器。
"""
