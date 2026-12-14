# Docs as Code: 소프트웨어처럼 만드는 데이터시트

AsciiDoc 소스 하나로 가상의 **MIPI CSI-2 RX IP** 데이터시트를 두 구성으로 만듭니다.
풀 리퀘스트마다 문장 검사, 소스 점검, 엄격한 PDF 빌드를 거칩니다.

**결과물:** [단일 스트림 PDF](pdf/csi2-rx-ip-datasheet-single-stream.pdf) · [다중 스트림 PDF](pdf/csi2-rx-ip-datasheet-multi-stream.pdf)

![표지 두 개](assets/covers.png)

- **단일 소스.** 제품 이름이 아니라 기능 플래그가 구성마다 들어갈 내용을 고릅니다.
- **데이터는 CSV로.** 신호, 구성 값, 레지스터 맵이 CSV이고, 레지스터 표는 스크립트가 만듭니다.
- **CI 품질 게이트.** Vale이 문체와 용어를 검사하고, 점검 스크립트는 깨진 참조와 그 구성에 없는 레지스터 필드를 잡습니다.

자세히: [How it works](docs/how-it-works.md) · [English README](README.md)

> IP와 그 신호, 레지스터는 지어낸 것입니다. 데이터시트 내용은 공개된 MIPI CSI-2와 D-PHY 규격을 따릅니다.
