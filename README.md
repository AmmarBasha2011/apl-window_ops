Last updated: 2026-12-06

# مكتبة window_ops للغة APL

مكتبة window_ops للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `window_ops`.

## التثبيت

```
عمار مكتبة تحميل window_ops
```

أو من داخل مشروعك:

```apl
استورد window_ops
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `window_ops`، فلازم تكون متسطبة:

```
pip install window_ops
```

## الكلمات اللي بتضيفها

**41 عنصراً عربياً** (الدوال: 41، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `نافذة_وبس_ونلين_EWM_متوسط` | `window_ops.online.EWMMean` | دالة |
| `نافذة_وبس_ونلين_EWM_متوسط_حدّث` | `window_ops.online.EWMMean.update` | دالة |
| `نافذة_وبس_ونلين_EWM_متوسط_فيت_ترانسفورم` | `window_ops.online.EWMMean.fit_transform` | دالة |
| `نافذة_وبس_ونلين_أساس_سيسونال_يكسباندينج` | `window_ops.online.BaseSeasonalExpanding` | دالة |
| `نافذة_وبس_ونلين_أساس_سيسونال_يكسباندينج_حدّث` | `window_ops.online.BaseSeasonalExpanding.update` | دالة |
| `نافذة_وبس_ونلين_أساس_سيسونال_يكسباندينج_فيت_ترانسفورم` | `window_ops.online.BaseSeasonalExpanding.fit_transform` | دالة |
| `نافذة_وبس_ونلين_أساس_ونلين_رولينج` | `window_ops.online.BaseOnlineRolling` | دالة |
| `نافذة_وبس_ونلين_أساس_ونلين_رولينج_حدّث` | `window_ops.online.BaseOnlineRolling.update` | دالة |
| `نافذة_وبس_ونلين_أساس_ونلين_رولينج_فيت_ترانسفورم` | `window_ops.online.BaseOnlineRolling.fit_transform` | دالة |
| `نافذة_وبس_ونلين_أساس_ونلين_سيسونال_رولينج` | `window_ops.online.BaseOnlineSeasonalRolling` | دالة |
| `نافذة_وبس_ونلين_أساس_ونلين_سيسونال_رولينج_حدّث` | `window_ops.online.BaseOnlineSeasonalRolling.update` | دالة |
| `نافذة_وبس_ونلين_أساس_ونلين_سيسونال_رولينج_فيت_ترانسفورم` | `window_ops.online.BaseOnlineSeasonalRolling.fit_transform` | دالة |
| `نافذة_وبس_ونلين_رولينج_أدنى` | `window_ops.online.RollingMin` | دالة |
| `نافذة_وبس_ونلين_رولينج_أقصى` | `window_ops.online.RollingMax` | دالة |
| `نافذة_وبس_ونلين_رولينج_ستد` | `window_ops.online.RollingStd` | دالة |
| `نافذة_وبس_ونلين_رولينج_ستد_حدّث` | `window_ops.online.RollingStd.update` | دالة |
| `نافذة_وبس_ونلين_رولينج_ستد_فيت_ترانسفورم` | `window_ops.online.RollingStd.fit_transform` | دالة |
| `نافذة_وبس_ونلين_رولينج_متوسط` | `window_ops.online.RollingMean` | دالة |
| `نافذة_وبس_ونلين_سيسونال_رولينج_أدنى` | `window_ops.online.SeasonalRollingMin` | دالة |
| `نافذة_وبس_ونلين_سيسونال_رولينج_أقصى` | `window_ops.online.SeasonalRollingMax` | دالة |
| `نافذة_وبس_ونلين_سيسونال_رولينج_ستد` | `window_ops.online.SeasonalRollingStd` | دالة |
| `نافذة_وبس_ونلين_سيسونال_رولينج_متوسط` | `window_ops.online.SeasonalRollingMean` | دالة |
| `نافذة_وبس_ونلين_سيسونال_يكسباندينج_أدنى` | `window_ops.online.SeasonalExpandingMin` | دالة |
| `نافذة_وبس_ونلين_سيسونال_يكسباندينج_أقصى` | `window_ops.online.SeasonalExpandingMax` | دالة |
| `نافذة_وبس_ونلين_سيسونال_يكسباندينج_ستد` | `window_ops.online.SeasonalExpandingStd` | دالة |
| `نافذة_وبس_ونلين_سيسونال_يكسباندينج_متوسط` | `window_ops.online.SeasonalExpandingMean` | دالة |
| `نافذة_وبس_ونلين_شيفت` | `window_ops.online.Shift` | دالة |
| `نافذة_وبس_ونلين_شيفت_حدّث` | `window_ops.online.Shift.update` | دالة |
| `نافذة_وبس_ونلين_شيفت_فيت_ترانسفورم` | `window_ops.online.Shift.fit_transform` | دالة |
| `نافذة_وبس_ونلين_يكسباندينج_أدنى` | `window_ops.online.ExpandingMin` | دالة |
| `نافذة_وبس_ونلين_يكسباندينج_أدنى_حدّث` | `window_ops.online.ExpandingMin.update` | دالة |
| `نافذة_وبس_ونلين_يكسباندينج_أدنى_فيت_ترانسفورم` | `window_ops.online.ExpandingMin.fit_transform` | دالة |
| `نافذة_وبس_ونلين_يكسباندينج_أقصى` | `window_ops.online.ExpandingMax` | دالة |
| `نافذة_وبس_ونلين_يكسباندينج_أقصى_حدّث` | `window_ops.online.ExpandingMax.update` | دالة |
| `نافذة_وبس_ونلين_يكسباندينج_أقصى_فيت_ترانسفورم` | `window_ops.online.ExpandingMax.fit_transform` | دالة |
| `نافذة_وبس_ونلين_يكسباندينج_ستد` | `window_ops.online.ExpandingStd` | دالة |
| `نافذة_وبس_ونلين_يكسباندينج_ستد_حدّث` | `window_ops.online.ExpandingStd.update` | دالة |
| `نافذة_وبس_ونلين_يكسباندينج_ستد_فيت_ترانسفورم` | `window_ops.online.ExpandingStd.fit_transform` | دالة |
| `نافذة_وبس_ونلين_يكسباندينج_متوسط` | `window_ops.online.ExpandingMean` | دالة |
| `نافذة_وبس_ونلين_يكسباندينج_متوسط_حدّث` | `window_ops.online.ExpandingMean.update` | دالة |
| `نافذة_وبس_ونلين_يكسباندينج_متوسط_فيت_ترانسفورم` | `window_ops.online.ExpandingMean.fit_transform` | دالة |
