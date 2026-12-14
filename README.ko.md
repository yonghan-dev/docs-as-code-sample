# Docs as Code: 소프트웨어처럼 만드는 데이터시트

가상의 **MIPI CSI-2 RX IP** 데이터시트를 두 구성으로, 소스 트리 하나에서 만드는 저장소입니다.
원고는 일반 AsciiDoc, CSV 표, draw.io 그림입니다. Asciidoctor PDF가 PDF를 만들고,
풀 리퀘스트마다 GitHub Actions에서 문장 검사, 소스 점검, 전체 빌드를 거칩니다.

> IP와 그 신호, 레지스터는 지어낸 것입니다. 데이터시트 내용은 공개된 MIPI CSI-2와 D-PHY 규격을 따릅니다.

[English README](README.md)

![표지 두 개](assets/covers.png)

## 결과물

| 구성 | 데이터시트 |
|---|---|
| 단일 스트림: 16비트 PPI, 출력 스트림 1개, 클록당 최대 2픽셀 | [csi2-rx-ip-datasheet-single-stream.pdf](pdf/csi2-rx-ip-datasheet-single-stream.pdf) |
| 다중 스트림: 32비트 PPI, 출력 스트림 4개, 클록당 최대 4픽셀 | [csi2-rx-ip-datasheet-multi-stream.pdf](pdf/csi2-rx-ip-datasheet-multi-stream.pdf) |

## 이 저장소에서 볼 수 있는 것

| 실천 | 이 저장소에서는 | 볼 곳 |
|---|---|---|
| **단일 소스** | 문서 하나에서 두 구성을 만듭니다. 구성 파일이 기능 플래그(`multi_stream`, `ppi32`)와 값을 정하고, 본문 조건문은 제품 이름이 아니라 플래그를 봅니다. | [`src/config`](src/config) |
| **사실은 한 곳에** | 버스 폭, 레인 속도, 클록 한계, 계산 예제를 속성으로 정의합니다. 본문과 표 셀은 이름으로 참조합니다. | [`src/config`](src/config) |
| **데이터는 CSV로** | 신호 목록, 구성 값, 레지스터 맵이 CSV 파일입니다. diff에 바뀐 셀이 그대로 보입니다. | [`src/data`](src/data) |
| **생성되는 레지스터 표** | 스크립트가 `registers.csv`에서 레지스터 표를 만들고, 그 구성에 있는 레지스터만 넣습니다. | [`tools/gen_registers.py`](tools/gen_registers.py) |
| **편집 가능한 그림** | 그림은 `.drawio.svg`로 저장한 draw.io 파일입니다. draw.io에서 바로 열어 고치고, 문서는 그 파일을 그대로 씁니다. | [`src/images`](src/images) |
| **내용과 양식 분리** | 글꼴, 색, 표지, 바닥글은 테마 파일 하나에 있습니다. | [`theme`](theme) |
| **자동 품질 게이트** | Vale로 문체와 용어를 검사합니다. 점검 스크립트는 Asciidoctor 경고, 그리고 그 구성의 레지스터 맵에 없는 `REGISTER.FIELD`가 하나라도 있으면 실패합니다. | [`.github/workflows`](.github/workflows) |

![같은 소스에서 나온 두 구성의 쪽](assets/variants.png)

## 빌드

```sh
gem install asciidoctor-pdf             # Ruby

python tools/build.py                   # PDF 2개
python tools/build.py -c multi-stream   # 구성 하나
python tools/check_docs.py              # 소스 점검
vale sync && vale src                   # 문장 검사
```

## 설계 결정

- **조건문은 제품 이름이 아니라 기능 플래그를 봅니다.** `ifdef::multi_stream[]`은 그 블록이 왜 있는지 말해 주고,
  같은 기능을 가진 세 번째 구성이 생겨도 그대로 맞습니다.
- **데이터를 되풀이하는 것만 생성합니다.** 레지스터 표는 `registers.csv`를 되풀이하므로 스크립트가 만듭니다.
  그림은 설계 판단이 들어가므로 draw.io에서 직접 그립니다.
- **조건은 내용이 다른 곳에만 겁니다.** 블록 단위로만 쓰고 문장 중간에는 쓰지 않으므로 어느 구성도 한 편의 문서로 읽힙니다.
- **공개 도구만 씁니다.** 표준 AsciiDoc, Asciidoctor PDF, draw.io, Vale만 쓰므로 누구나 clone해서 PDF를 빌드할 수 있습니다.
