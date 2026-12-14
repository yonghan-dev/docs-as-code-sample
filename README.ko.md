# Docs as Code: 소프트웨어처럼 만드는 데이터시트 한 장

AsciiDoc 소스 하나로 가상의 **MIPI CSI-2 RX IP** 데이터시트 중 *Clocks and Timing* 절을 두 구성으로 만듭니다.
풀 리퀘스트마다 문장 검사, 소스 점검, 엄격한 PDF 빌드를 거칩니다.

**결과물:** [단일 스트림 PDF](pdf/csi2-rx-ip-datasheet-single-stream.pdf) · [다중 스트림 PDF](pdf/csi2-rx-ip-datasheet-multi-stream.pdf)

![두 구성의 같은 쪽](assets/pages.png)

## 동작 방식

| 실천 | 볼 곳 |
|---|---|
| **단일 소스.** 클록 한계와 계산 예제는 구성 파일의 속성입니다. 본문은 이름으로 참조하므로 같은 문장이 구성마다 맞는 숫자를 보여 줍니다. | [`src/config`](src/config) |
| **표는 CSV로.** diff에 바뀐 셀이 그대로 보입니다. | [`src/data`](src/data) |
| **편집 가능한 그림.** `.drawio.svg`로 저장한 draw.io 파일을 문서가 그대로 씁니다. | [`src/images`](src/images) |
| **CI 품질 게이트.** Vale이 문체와 용어를, 점검 스크립트가 Asciidoctor 경고와 빠진 그림을 잡습니다. | [`.github/workflows`](.github/workflows) |

## 빌드

```sh
gem install asciidoctor-pdf     # Ruby
python tools/build.py           # PDF 2개
python tools/check_docs.py      # 소스 점검
vale sync && vale src           # 문장 검사
```

[English README](README.md)

> IP와 그 신호, 한계값은 지어낸 것입니다. 본문은 공개된 MIPI CSI-2와 D-PHY 규격을 따릅니다.
