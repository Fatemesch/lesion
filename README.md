# Enhancing Polyp Segmentation via Encoder Attention and Dynamic Kernel Update

This repository contains the implementation of our research work:  
**"Enhancing Polyp Segmentation via Encoder Attention and Dynamic Kernel Update"**  
by **Fatemeh Salahi Chashmi\*** (University of Tehran) and **Roya Sotoudeh\*** (Urmia University).  
\* Equal contribution.

---

## Abstract

Polyp segmentation is a critical step in colorectal cancer detection, but remains challenging due to the varied shapes, sizes, and low-contrast boundaries of polyps in medical imaging.  

We present a **novel framework** that combines:
- **Dynamic Kernel (DK) mechanism**: Iteratively refines segmentation predictions across decoding stages, initialized by a global context vector.  
- **Encoder Attention (EA) module**: Aggregates multi-scale features from all encoder layers to capture lesion-specific characteristics.  
- **Unified Channel Adaptation (UCA)**: Standardizes feature dimensions across the decoder, ensuring efficient and consistent feature fusion.

---

## Contributions

- **Encoder Attention (EA):** Captures critical lesion features by attending across all encoder stages.  
- **Dynamic Kernel (DK):** Refines segmentation iteratively, adapting to complex polyp boundaries.  
- **Unified Channel Adaptation (UCA):** Simplifies decoder design, improving efficiency without accuracy loss.  
- **Superior results** on public benchmarks, with higher Dice and IoU compared to UNet, PraNet, LDNet, and others.

---

## Architecture

<p align="center">
  <img src="figures/draw_io_arch.png" width="80%" />
</p>

**Figure:** Proposed architecture with Encoder Attention (EA), Dynamic Kernel (DK), and Unified Channel Adaptation (UCA).  

---

## Results

### Comparison with State-of-the-Art

| Method   | Dataset      | Dice (%) | IoU (%) | Precision (%) | Recall (%) |
|----------|-------------|----------|---------|---------------|------------|
| UNet     | Kvasir-SEG  | 82.60    | 73.39   | 84.28         | 87.04      |
| PraNet   | Kvasir-SEG  | 90.32    | 84.55   | 89.87         | 93.90      |
| LDNet    | Kvasir-SEG  | 90.70    | 85.30   | 92.04         | 92.72      |
| **Ours** | Kvasir-SEG  | **93.74**| **88.16**| **93.24**     | **94.11** |
| UNet     | CVC-ClinicDB| 85.12    | 77.78   | 85.10         | 88.61      |
| PraNet   | CVC-ClinicDB| 93.49    | 88.08   | 92.25         | 95.22      |
| LDNet    | CVC-ClinicDB| 94.31    | 89.48   | 94.53         | 94.49      |
| **Ours** | CVC-ClinicDB| **94.89**| **90.29**| **94.50**     | **95.16** |

---

## Dataset

We evaluate our model on two widely used benchmarks:
- **Kvasir-SEG**: 1000 polyp images with pixel-level annotations.  
- **CVC-ClinicDB**: 612 images annotated from colonoscopy videos.

Both datasets are available for research purposes:  
- [Kvasir-SEG Dataset](https://datasets.simula.no/kvasir-seg/)  
- [CVC-ClinicDB Dataset](https://polyp.grand-challenge.org/CVCClinicDB/)

---

## Implementation Details

- **Backbone:** Res2Net-50 pretrained on ImageNet  
- **Loss:** Binary Cross-Entropy + Dice Loss  
- **Optimizer:** SGD with momentum (0.9), weight decay (1e-5), initial LR=4e-4 (poly decay)  
- **Augmentations:** Random flips, rotations, and cropping  
- **Input Size:** 256 × 256  
- **Batch Size:** 32  

---

## Citation

If you use this code or build upon our work, please cite:

```
@inproceedings{salahi2025polyp,
title={Enhancing Polyp Segmentation via Encoder Attention and Dynamic Kernel Update},
author={Salahi Chashmi, Fatemeh and Sotoudeh, Roya},
booktitle={IEEE Conference Proceedings},
year={2025}
}

```

This work has been built on top of the following architecture with modfications in the architecture:


```
@inproceedings{zhang2022lesion,
  title={Lesion-Aware Dynamic Kernel for Polyp Segmentation},
  author={Zhang, Ruifei and Lai, Peiwen and Wan, Xiang and Fan, De-Jun and Gao, Feng and Wu, Xiao-Jian and Li, Guanbin},
  booktitle={International Conference on Medical Image Computing and Computer-Assisted Intervention},
  pages={99--109},
  year={2022},
  organization={Springer}
}


```

## Reproducing

####  1. Training

```bash
python train.py  --root /path-to-project  --mode train
--train_data_dir /path-to-train_data   --valid_data_dir  /path-to-valid_data
```



####  2. Inference

```bash
python test.py  --root /path-to-project  --mode test  --load_ckpt checkpoint  
--test_data_dir  /path-to-test_data
```




