---
title: "시작하기"
description: "hiway-kit을 설치하고, 작업 크기에 맞는 만큼만 절차를 태웁니다."
seo:
  title: "hiway-kit 설치·시작하기 — Claude Code·Codex"
  description: "Claude Code·Codex·Antigravity에 hiway-kit 플러그인을 설치하고 첫 계획·검증 루프를 실행하는 가이드입니다."
publishDate: 2026-10-02
lastmod: 2026-12-13
weight: 1
---

## 설치 전에

[클로드 코드(Claude Code) CLI](https://claude.com/product/claude-code)가 필요합니다(`claude --version`). 킷의 훅은 이 머신의 `python3` 3.9 이상에서 돕니다. macOS 시스템 Python도 해당합니다. 더 낮은 버전이면 훅이 아무 일도 하지 않고, 세션이 한 번 경고합니다.

## Claude Code에 설치

두 경로 중 **하나만** 고르세요. 둘 다 설치하면 모든 스킬이 두 번 로드되고 버전이 섞입니다.

**Anthropic 디렉토리에서.** Claude Code에 내장돼 있어 마켓플레이스를 추가할 필요가 없습니다.

```text
/plugin install hiway-kit@anthropic-plugin-directory
```

**지금 디렉토리에서 설치되는 것**은 Anthropic의 심사를 통과한 이전 버전이며, 훅이 있습니다. 저장소보다 늦을 수 있으니 [최신 저장소 릴리스](/ko/changelog/)의 기능을 쓰려면 먼저 설치된 버전을 확인하세요.

**앞으로 바뀔 것.** 디렉토리에 올릴 버전은 축소판이며 아직 심사를 통과하지 않았습니다. 디렉토리는 command 훅, 스크립트 파일, 일부 에이전트 설정을 Verified 조직에게서만 받기 때문에, 축소판은 그것들을 뺀 킷 브랜치에서 만듭니다. 저장소 릴리스와 비교하면 훅(세션 시작 시 규칙 주입, 민감 경로 차단, 자동 포맷, 종료 시 검사), Python 도구, `code-intel`·`session-history`·`harness-export` 스킬이 없고, 파일을 고치는 에이전트는 worktree 격리 없이 돌아 커밋하지 않고 변경만 돌려주며 한 번에 하나씩 실행됩니다. 이 버전이 심사를 통과하면 디렉토리에서도 축소판이 설치됩니다. 최신 버전과 전체 기능은 아래의 레포 마켓플레이스로 설치하세요.

**레포를 마켓플레이스로.** 업데이트하는 즉시 `main`을 따라가고, 훅이 포함됩니다.

```text
/plugin marketplace add This-HW/hiway-kit
/plugin install hiway-kit@hiway-kit
```

업데이트는 마켓플레이스를 새로 고치면 새 버전이 반영됩니다.

```text
/plugin marketplace update hiway-kit
```

### 설치는 이 프로젝트가 아니라 머신 전체를 바꾼다

플러그인은 사용자 범위로 설치됩니다. 설치·업데이트·제거는 이미 실행 중인 세션을 포함해 이 머신의 모든 세션의 훅 등록과 규칙 주입을 바꿉니다. 실행 중이던 세션은 처음 받은 컨텍스트를 그대로 갖지만, 훅은 중간에 경로를 잃을 수 있습니다. 긴 작업이 돌고 있지 않을 때 하거나, 끝난 뒤 실행 중이던 세션을 다시 시작하세요.

같은 스킬을 싣는 킷 두 개를 동시에 쓰지 마세요. 플러그인 별칭이 없어서 둘 다 등록됩니다.

## 첫 작업

설치한 버전에 훅이 있으면 세션이 시작될 때 킷이 규칙과 짧은 워크플로 안내를 주입합니다. 스킬과 에이전트는 어느 경로로 설치해도 동작합니다. 그다음은 작업 크기가 경로를 정합니다.

| 크기 | 경로 |
| --- | --- |
| 작은 작업·버그 | 바로 구현하고 완료 조건 명령으로 검증 |
| 중간 | `/plan-task` → `/auto-dev` |
| 큰 새 기능 | `/brainstorming` → `/plan-task` → `/auto-dev` |

크기 판정은 `plan-task`가 맡습니다. 중간·큰 작업이면 `docs/plans/<날짜>-<slug>/plan.md`를 쓰고, 그 `## 완료 조건` 절에는 설명이 아니라 명령을 적습니다. `auto-dev`는 그 명령을 체크리스트 항목으로 만들고, 명령이 0으로 끝난 항목만 통과로 표시합니다.

작업 중 생기는 질문에는 등급을 매깁니다. 데이터 무결성·보안·금융·핵심 비즈니스에 닿는 P0만 작업을 멈추고 묻고, 나머지는 기본값을 적고 진행합니다.

자주 쓰게 될 다른 스킬: 현재 변경분에 린트·적대적 리뷰·(민감한 파일이 바뀌었으면) 보안 점검을 거는 `/review`, 에러나 트레이스백을 들고 가는 `/debug`, 테스트를 돌리고 실패를 고치는 `/test`. 이것들이 기대는 생각은 [개념](/ko/docs/concepts/)에서 설명합니다.

## 코덱스(Codex) {#codex}

Codex에서 훅까지 쓰려면 GitHub 저장소를 플러그인 마켓플레이스로 추가합니다.

```bash
codex plugin marketplace add This-HW/hiway-kit
codex plugin add hiway-kit@hiway-kit-marketplace
codex plugin list   # hiway-kit@hiway-kit-marketplace 가 보이면 성공
```

이미 로컬에 클론한 버전을 설치하려면 `codex plugin marketplace add`에 그 경로를 넘기세요.

**OpenAI 플러그인 디렉토리.** [OpenAI 플러그인 디렉토리의 공개 페이지](https://chatgpt.com/plugins/plugins_6abc67995c388191977668e2923ed962)에도 킷이 올라와 있습니다. 이 버전에는 스킬만 있고 훅과 에이전트가 없어서, 세션을 시작할 때 규칙이 주입되지 않습니다. 디렉토리와 저장소 마켓플레이스는 배포 경로가 달라 버전이 다를 수 있습니다. 디렉토리가 제공하는 버전은 그 페이지에 표시됩니다. 이 절의 명령은 저장소 마켓플레이스 기준입니다.

**훅을 승인합니다.** 저장소 마켓플레이스로 설치한 뒤 프로젝트에서 대화형 `codex` 세션을 열고 Codex가 물으면 훅을 승인하세요. Codex 0.164 이상은 킷을 업데이트할 때마다 다시 묻고, 승인하기 전까지 훅이 실행되지 않습니다. 비대화형 `codex exec`에는 프롬프트가 없어서 `--dangerously-bypass-hook-trust`를 주지 않으면 훅이 계속 건너뛰어집니다. 이미 신뢰하는 환경에서만 쓰세요.

훅이 없어도 규칙은 `AGENTS.md`로 Codex에 닿습니다(`/harness-export`로 내보냅니다). Codex는 서브에이전트를 노출하지 않으므로, 에이전트를 지정하는 스킬은 같은 계약을 세션 안에서 수행합니다.

제거:

```bash
codex plugin remove hiway-kit@hiway-kit-marketplace
codex plugin marketplace remove hiway-kit-marketplace
```

## 안티그래비티(Antigravity) {#antigravity}

GitHub 저장소에서 바로 설치하거나(`agy`가 저장소 안의 `plugins/common`을 찾습니다), 로컬 클론을 검증한 뒤 설치합니다.

```bash
agy plugin install https://github.com/This-HW/hiway-kit
# 또는 로컬 클론에서:
agy plugin validate /path/to/hiway-kit/plugins/common
agy plugin install /path/to/hiway-kit/plugins/common
agy plugin list   # hiway-kit 이 보이면 성공
```

Antigravity는 스킬은 인식하지만 `rules/` 디렉토리와 에이전트는 인식하지 않습니다(에이전트의 `model:` frontmatter 때문입니다). 그래서 규칙은 `AGENTS.md`·`GEMINI.md` 로만 전달되니, 프로젝트에서 `/harness-export`를 실행하세요. Antigravity의 공식 공개 레지스트리는 확인되지 않았습니다. 제거는 `agy plugin uninstall hiway-kit`.
