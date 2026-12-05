# مكتبة ds_store للغة APL

مكتبة ds_store للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ds_store`.

## التثبيت

```
عمار مكتبة تحميل ds_store
```

أو من داخل مشروعك:

```apl
استورد ds_store
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ds_store`، فلازم تكون متسطبة:

```
pip install ds_store
```

## الكلمات اللي بتضيفها

**43 عنصراً عربياً** (الدوال: 43، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دس_ستور_بودي_الوكاتور` | `ds_store.buddy.Allocator` | دالة |
| `دس_ستور_بودي_الوكاتور_أغلق` | `ds_store.buddy.Allocator.close` | دالة |
| `دس_ستور_بودي_الوكاتور_افتح` | `ds_store.buddy.Allocator.open` | دالة |
| `دس_ستور_بودي_الوكاتور_اقرأ` | `ds_store.buddy.Allocator.read` | دالة |
| `دس_ستور_بودي_الوكاتور_اكتب` | `ds_store.buddy.Allocator.write` | دالة |
| `دس_ستور_بودي_الوكاتور_الوكات` | `ds_store.buddy.Allocator.allocate` | دالة |
| `دس_ستور_بودي_الوكاتور_جلب_بلوك` | `ds_store.buddy.Allocator.get_block` | دالة |
| `دس_ستور_بودي_الوكاتور_ريليس` | `ds_store.buddy.Allocator.release` | دالة |
| `دس_ستور_بودي_الوكاتور_فلوش` | `ds_store.buddy.Allocator.flush` | دالة |
| `دس_ستور_بودي_الوكاتور_مفاتيح` | `ds_store.buddy.Allocator.keys` | دالة |
| `دس_ستور_بودي_الوكاتور_يتيركيس` | `ds_store.buddy.Allocator.iterkeys` | دالة |
| `دس_ستور_بودي_بلوك` | `ds_store.buddy.Block` | دالة |
| `دس_ستور_بودي_بلوك_أدرج` | `ds_store.buddy.Block.insert` | دالة |
| `دس_ستور_بودي_بلوك_أغلق` | `ds_store.buddy.Block.close` | دالة |
| `دس_ستور_بودي_بلوك_ابحث` | `ds_store.buddy.Block.seek` | دالة |
| `دس_ستور_بودي_بلوك_احذف` | `ds_store.buddy.Block.delete` | دالة |
| `دس_ستور_بودي_بلوك_اقرأ` | `ds_store.buddy.Block.read` | دالة |
| `دس_ستور_بودي_بلوك_اكتب` | `ds_store.buddy.Block.write` | دالة |
| `دس_ستور_بودي_بلوك_تيل` | `ds_store.buddy.Block.tell` | دالة |
| `دس_ستور_بودي_بلوك_زيرو_فيل` | `ds_store.buddy.Block.zero_fill` | دالة |
| `دس_ستور_بودي_بلوك_فلوش` | `ds_store.buddy.Block.flush` | دالة |
| `دس_ستور_بودي_بلوك_ينفاليدات` | `ds_store.buddy.Block.invalidate` | دالة |
| `دس_ستور_بودي_بودي_خطأ` | `ds_store.buddy.BuddyError` | دالة |
| `دس_ستور_ستور_DS_ستور` | `ds_store.store.DSStore` | دالة |
| `دس_ستور_ستور_DS_ستور_أدرج` | `ds_store.store.DSStore.insert` | دالة |
| `دس_ستور_ستور_DS_ستور_أغلق` | `ds_store.store.DSStore.close` | دالة |
| `دس_ستور_ستور_DS_ستور_احذف` | `ds_store.store.DSStore.delete` | دالة |
| `دس_ستور_ستور_DS_ستور_افتح` | `ds_store.store.DSStore.open` | دالة |
| `دس_ستور_ستور_DS_ستور_جد` | `ds_store.store.DSStore.find` | دالة |
| `دس_ستور_ستور_DS_ستور_فلوش` | `ds_store.store.DSStore.flush` | دالة |
| `دس_ستور_ستور_DS_ستور_ينتري` | `ds_store.store.DSStoreEntry` | دالة |
| `دس_ستور_ستور_DS_ستور_ينتري_اقرأ` | `ds_store.store.DSStoreEntry.read` | دالة |
| `دس_ستور_ستور_DS_ستور_ينتري_اكتب` | `ds_store.store.DSStoreEntry.write` | دالة |
| `دس_ستور_ستور_DS_ستور_ينتري_بيت_طول` | `ds_store.store.DSStoreEntry.byte_length` | دالة |
| `دس_ستور_ستور_I_لوك_كوديك` | `ds_store.store.ILocCodec` | دالة |
| `دس_ستور_ستور_I_لوك_كوديك_ديكود` | `ds_store.store.ILocCodec.decode` | دالة |
| `دس_ستور_ستور_I_لوك_كوديك_ينكود` | `ds_store.store.ILocCodec.encode` | دالة |
| `دس_ستور_ستور_بليست_كوديك` | `ds_store.store.PlistCodec` | دالة |
| `دس_ستور_ستور_بليست_كوديك_ديكود` | `ds_store.store.PlistCodec.decode` | دالة |
| `دس_ستور_ستور_بليست_كوديك_ينكود` | `ds_store.store.PlistCodec.encode` | دالة |
| `دس_ستور_ستور_بوكمارك_كوديك` | `ds_store.store.BookmarkCodec` | دالة |
| `دس_ستور_ستور_بوكمارك_كوديك_ديكود` | `ds_store.store.BookmarkCodec.decode` | دالة |
| `دس_ستور_ستور_بوكمارك_كوديك_ينكود` | `ds_store.store.BookmarkCodec.encode` | دالة |
