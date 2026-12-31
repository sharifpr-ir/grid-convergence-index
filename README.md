# Grid Convergence Index (GCI)

Did your mesh study converge, and how large is the remaining error? Give one result on three grids and this small tool returns the observed order of accuracy, the extrapolated value and the GCI. It comes as a MATLAB function and as a Python script. Neither needs an extra package.

**[Open the online calculator](https://sharifpr-ir.github.io/grid-convergence-index/)** (nothing to install)

[راهنمای فارسی](#راهنمای-فارسی)

## Use

Always give the **fine grid first**.

```matlab
% results on 18000, 8000 and 4500 cells of a 2D mesh
out = gci([6.063 5.972 5.863], 1 ./ sqrt([18000 8000 4500]));
```

```bash
pip install grid-convergence-index
gci 6.063 5.972 5.863 --cells 18000 8000 4500 --dim 2
```

```
Refinement ratios  : 1.500, 1.333
Convergence        : monotonic
Observed order     : 1.53
Extrapolated value : 6.1685
GCI, fine grid     : 2.17 %
GCI, medium grid   : 4.11 %
```

## Checks

The tests reproduce the three sample columns of the source paper:

| Results, fine to coarse | Cells | Order | Extrapolated | GCI, fine |
|---|---|---|---|---|
| 6.063, 5.972, 5.863 | 18000, 8000, 4500 | 1.53 | 6.1685 | 2.2 % |
| 10.7880, 10.7250, 10.6050 | 18000, 4500, 980 | 0.75 | 10.8801 | 1.1 % |
| 6.0042, 5.9624, 6.0909 | 18000, 4500, 980 | 1.51 | 6.0269 | 0.5 % |

A second test integrates sin(x) with the trapezoid rule, where the order (2) and the answer (2) are known.

## Limits

- The three grids must be similar: refine everywhere by the same ratio, ideally above 1.3.
- An observed order far from the order of your scheme means the grids are not in the asymptotic range. Do not trust the GCI then.
- Stop the iterations well below the grid error first, or the study measures the solver and not the mesh.
- The GCI covers the grid error only. It says nothing about a wrong model or boundary condition.
- The tool stops with an error when two grids give the same value or when no order can be found.

## Source of the method

I. B. Celik, U. Ghia, P. J. Roache, C. J. Freitas, H. Coleman, P. E. Raad, "Procedure for Estimation and Reporting of Uncertainty Due to Discretization in CFD Applications", *Journal of Fluids Engineering* 130 (2008) 078001. https://doi.org/10.1115/1.2960953

<div dir="rtl">

## راهنمای فارسی

این ابزار نشان می‌دهد نتیجه شبیه‌سازی شما چقدر به شبکه وابسته است. یک نتیجه مهم، مثلاً ضریب پسا یا دمای بیشینه، را از سه شبکه بردارید و به ابزار بدهید.

۱. سه شبکه بسازید: ریز، متوسط و درشت. نسبت اندازه سلول‌ها بهتر است بیشتر از ۱٫۳ باشد و کل شبکه با یک نسبت ریز شود.

۲. هر سه حل را تا جایی ادامه دهید که باقی‌مانده‌ها ثابت شوند. تنظیمات حل در هر سه یکسان بماند.

۳. نتیجه‌ها را از شبکه ریز به درشت وارد کنید.

۴. مرتبه دقت خروجی را با مرتبه روش حل مقایسه کنید. اگر خیلی فرق دارد، شبکه‌ها هنوز مناسب نیستند.

۵. در گزارش بنویسید: تعداد سلول‌ها، سه نتیجه، مرتبه دقت، مقدار برون‌یابی‌شده و درصد GCI.

عدد GCI فقط خطای شبکه را می‌سنجد و درستی مدل یا شرایط مرزی را نشان نمی‌دهد.

این ابزار را تیم [شریف پروژه](https://sharifpr.ir/) نوشته است. استفاده و تغییر آن آزاد است (مجوز MIT).

</div>
