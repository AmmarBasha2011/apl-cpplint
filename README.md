Last updated: 2026-12-04

# مكتبة cpplint للغة APL

مكتبة cpplint للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cpplint`.

## التثبيت

```
عمار مكتبة تحميل cpplint
```

أو من داخل مشروعك:

```apl
استورد cpplint
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cpplint`، فلازم تكون متسطبة:

```
pip install cpplint
```

## الكلمات اللي بتضيفها

**118 عنصراً عربياً** (الدوال: 118، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كبلينت_أغلق_يكسبريسيون` | `cpplint.CloseExpression` | دالة |
| `كبلينت_احذف_مولتي_سطر_كومينتس` | `cpplint.RemoveMultiLineComments` | دالة |
| `كبلينت_احذف_مولتي_سطر_كومينتس_فروم_مدى` | `cpplint.RemoveMultiLineCommentsFromRange` | دالة |
| `كبلينت_اعكس_أغلق_يكسبريسيون` | `cpplint.ReverseCloseExpression` | دالة |
| `كبلينت_بارس_ارجومينتس` | `cpplint.ParseArguments` | دالة |
| `كبلينت_بارس_نولينت_سوبريسيونس` | `cpplint.ParseNolintSuppressions` | دالة |
| `كبلينت_بروسيس_إعداد_وفيريديس` | `cpplint.ProcessConfigOverrides` | دالة |
| `كبلينت_بروسيس_تضمين_وردير_خيار` | `cpplint.ProcessIncludeOrderOption` | دالة |
| `كبلينت_بروسيس_جلوبال_سوبريسيونس` | `cpplint.ProcessGlobalSuppressions` | دالة |
| `كبلينت_بروسيس_سطر` | `cpplint.ProcessLine` | دالة |
| `كبلينت_بروسيس_ملف` | `cpplint.ProcessFile` | دالة |
| `كبلينت_بروسيس_ملف_بيانات` | `cpplint.ProcessFileData` | دالة |
| `كبلينت_بروسيس_هب_هيديرس_خيار` | `cpplint.ProcessHppHeadersOption` | دالة |
| `كبلينت_بروسيس_يكستينسيونس_خيار` | `cpplint.ProcessExtensionsOption` | دالة |
| `كبلينت_برينت_فيرسيون` | `cpplint.PrintVersion` | دالة |
| `كبلينت_برينت_كاتيجوريس` | `cpplint.PrintCategories` | دالة |
| `كبلينت_برينت_وساج` | `cpplint.PrintUsage` | دالة |
| `كبلينت_تشيك_C_ستيل_كاست` | `cpplint.CheckCStyleCast` | دالة |
| `كبلينت_تشيك_الت_توكينس` | `cpplint.CheckAltTokens` | دالة |
| `كبلينت_تشيك_بارينثيسيس_سباسينج` | `cpplint.CheckParenthesisSpacing` | دالة |
| `كبلينت_تشيك_براسيس` | `cpplint.CheckBraces` | دالة |
| `كبلينت_تشيك_براسيس_سباسينج` | `cpplint.CheckBracesSpacing` | دالة |
| `كبلينت_تشيك_برينتف` | `cpplint.CheckPrintf` | دالة |
| `كبلينت_تشيك_بوسيكس_ثريدينج` | `cpplint.CheckPosixThreading` | دالة |
| `كبلينت_تشيك_تريلينج_سيميكولون` | `cpplint.CheckTrailingSemicolon` | دالة |
| `كبلينت_تشيك_تشيك` | `cpplint.CheckCheck` | دالة |
| `كبلينت_تشيك_تضمين_سطر` | `cpplint.CheckIncludeLine` | دالة |
| `كبلينت_تشيك_جلوبال_ستاتيك` | `cpplint.CheckGlobalStatic` | دالة |
| `كبلينت_تشيك_ريدوندانت_فيرتوال` | `cpplint.CheckRedundantVirtual` | دالة |
| `كبلينت_تشيك_ريدوندانت_وفيريد_ور_فينال` | `cpplint.CheckRedundantOverrideOrFinal` | دالة |
| `كبلينت_تشيك_سباسينج` | `cpplint.CheckSpacing` | دالة |
| `كبلينت_تشيك_سباسينج_فور_فونكتيون_استدعاء` | `cpplint.CheckSpacingForFunctionCall` | دالة |
| `كبلينت_تشيك_ستيل` | `cpplint.CheckStyle` | دالة |
| `كبلينت_تشيك_سيكتيون_سباسينج` | `cpplint.CheckSectionSpacing` | دالة |
| `كبلينت_تشيك_عنصر_يندينتاتيون_ين_ناميسباك` | `cpplint.CheckItemIndentationInNamespace` | دالة |
| `كبلينت_تشيك_فاصلة_سباسينج` | `cpplint.CheckCommaSpacing` | دالة |
| `كبلينت_تشيك_فلوج_ارجومينتس` | `cpplint.CheckVlogArguments` | دالة |
| `كبلينت_تشيك_فور_باد_تشاراكتيرس` | `cpplint.CheckForBadCharacters` | دالة |
| `كبلينت_تشيك_فور_تضمين_وهات_ياو_وس` | `cpplint.CheckForIncludeWhatYouUse` | دالة |
| `كبلينت_تشيك_فور_فونكتيون_لينجثس` | `cpplint.CheckForFunctionLengths` | دالة |
| `كبلينت_تشيك_فور_كوبيريغت` | `cpplint.CheckForCopyright` | دالة |
| `كبلينت_تشيك_فور_مولتيلين_كومينتس_اند_سترينجس` | `cpplint.CheckForMultilineCommentsAndStrings` | دالة |
| `كبلينت_تشيك_فور_ناميسباك_يندينتاتيون` | `cpplint.CheckForNamespaceIndentation` | دالة |
| `كبلينت_تشيك_فور_نون_ستاندارد_كونستروكتس` | `cpplint.CheckForNonStandardConstructs` | دالة |
| `كبلينت_تشيك_فور_نون_كونست_ريفيرينك` | `cpplint.CheckForNonConstReference` | دالة |
| `كبلينت_تشيك_فور_نيولين_عند_EOF` | `cpplint.CheckForNewlineAtEOF` | دالة |
| `كبلينت_تشيك_فور_هيدير_جوارد` | `cpplint.CheckForHeaderGuard` | دالة |
| `كبلينت_تشيك_كاستس` | `cpplint.CheckCasts` | دالة |
| `كبلينت_تشيك_كومينت` | `cpplint.CheckComment` | دالة |
| `كبلينت_تشيك_لانجواج` | `cpplint.CheckLanguage` | دالة |
| `كبلينت_تشيك_ماك_زوج_وسيس_ديدوكتيون` | `cpplint.CheckMakePairUsesDeduction` | دالة |
| `كبلينت_تشيك_هيدير_ملف_ينكلوديد` | `cpplint.CheckHeaderFileIncluded` | دالة |
| `كبلينت_تشيك_وبيراتور_سباسينج` | `cpplint.CheckOperatorSpacing` | دالة |
| `كبلينت_تشيك_يمبتي_بلوك_بودي` | `cpplint.CheckEmptyBlockBody` | دالة |
| `كبلينت_تشيك_ينفاليد_ينكريمينت` | `cpplint.CheckInvalidIncrement` | دالة |
| `كبلينت_جد_التالي_مولتي_سطر_كومينت_بدء` | `cpplint.FindNextMultiLineCommentStart` | دالة |
| `كبلينت_جد_التالي_مولتي_سطر_كومينت_نهاية` | `cpplint.FindNextMultiLineCommentEnd` | دالة |
| `كبلينت_جد_بدء_من_يكسبريسيون_ين_سطر` | `cpplint.FindStartOfExpressionInLine` | دالة |
| `كبلينت_جد_تشيك_ماكرو` | `cpplint.FindCheckMacro` | دالة |
| `كبلينت_جد_نهاية_من_يكسبريسيون_ين_سطر` | `cpplint.FindEndOfExpressionInLine` | دالة |
| `كبلينت_جلب_بريفياوس_نون_بلانك_سطر` | `cpplint.GetPreviousNonBlankLine` | دالة |
| `كبلينت_جلب_سطر_ويدث` | `cpplint.GetLineWidth` | دالة |
| `كبلينت_جلب_كل_يكستينسيونس` | `cpplint.GetAllExtensions` | دالة |
| `كبلينت_جلب_نون_هيدير_يكستينسيونس` | `cpplint.GetNonHeaderExtensions` | دالة |
| `كبلينت_جلب_هيدير_جوارد_CPP_فاريابل` | `cpplint.GetHeaderGuardCPPVariable` | دالة |
| `كبلينت_جلب_هيدير_يكستينسيونس` | `cpplint.GetHeaderExtensions` | دالة |
| `كبلينت_جلب_يندينت_ليفيل` | `cpplint.GetIndentLevel` | دالة |
| `كبلينت_خطأ` | `cpplint.Error` | دالة |
| `كبلينت_خطأ_سوبريسيونس` | `cpplint.ErrorSuppressions` | دالة |
| `كبلينت_خطأ_سوبريسيونس_أضف_جلوبال_سوبريسيون` | `cpplint.ErrorSuppressions.AddGlobalSuppression` | دالة |
| `كبلينت_خطأ_سوبريسيونس_أضف_سطر_سوبريسيون` | `cpplint.ErrorSuppressions.AddLineSuppression` | دالة |
| `كبلينت_خطأ_سوبريسيونس_امسح` | `cpplint.ErrorSuppressions.Clear` | دالة |
| `كبلينت_خطأ_سوبريسيونس_بدء_بلوك_سوبريسيون` | `cpplint.ErrorSuppressions.StartBlockSuppression` | دالة |
| `كبلينت_خطأ_سوبريسيونس_جلب_افتح_بلوك_بدء` | `cpplint.ErrorSuppressions.GetOpenBlockStart` | دالة |
| `كبلينت_خطأ_سوبريسيونس_نهاية_بلوك_سوبريسيون` | `cpplint.ErrorSuppressions.EndBlockSuppression` | دالة |
| `كبلينت_خطأ_سوبريسيونس_هل_سوبريسيد` | `cpplint.ErrorSuppressions.IsSuppressed` | دالة |
| `كبلينت_خطأ_سوبريسيونس_يملك_افتح_بلوك` | `cpplint.ErrorSuppressions.HasOpenBlock` | دالة |
| `كبلينت_ريبلاك_التيرنات_توكينس` | `cpplint.ReplaceAlternateTokens` | دالة |
| `كبلينت_ريسيت_نولينت_سوبريسيونس` | `cpplint.ResetNolintSuppressions` | دالة |
| `كبلينت_شاولد_تشيك_ناميسباك_يندينتاتيون` | `cpplint.ShouldCheckNamespaceIndentation` | دالة |
| `كبلينت_علم_كسكس_هيديرس` | `cpplint.FlagCxxHeaders` | دالة |
| `كبلينت_فيليس_بيلونج_إلى_سام_مودول` | `cpplint.FilesBelongToSameModule` | دالة |
| `كبلينت_كلينس_راو_سترينجس` | `cpplint.CleanseRawStrings` | دالة |
| `كبلينت_كلينس_كومينتس` | `cpplint.CleanseComments` | دالة |
| `كبلينت_كلينسيد_أسطر` | `cpplint.CleansedLines` | دالة |
| `كبلينت_كلينسيد_أسطر_نوم_أسطر` | `cpplint.CleansedLines.NumLines` | دالة |
| `كبلينت_مسار_قسّم_إلى_قائمة` | `cpplint.PathSplitToList` | دالة |
| `كبلينت_ملف_معلومات` | `cpplint.FileInfo` | دالة |
| `كبلينت_ملف_معلومات_أساس_اسم` | `cpplint.FileInfo.BaseName` | دالة |
| `كبلينت_ملف_معلومات_ريبوسيتوري_اسم` | `cpplint.FileInfo.RepositoryName` | دالة |
| `كبلينت_ملف_معلومات_فول_اسم` | `cpplint.FileInfo.FullName` | دالة |
| `كبلينت_ملف_معلومات_قسّم` | `cpplint.FileInfo.Split` | دالة |
| `كبلينت_ملف_معلومات_نو_يكستينسيون` | `cpplint.FileInfo.NoExtension` | دالة |
| `كبلينت_ملف_معلومات_هل_ساورك` | `cpplint.FileInfo.IsSource` | دالة |
| `كبلينت_ملف_معلومات_يكستينسيون` | `cpplint.FileInfo.Extension` | دالة |
| `كبلينت_مين` | `cpplint.main` | دالة |
| `كبلينت_نيستينج_حالة` | `cpplint.NestingState` | دالة |
| `كبلينت_نيستينج_حالة_حدّث` | `cpplint.NestingState.Update` | دالة |
| `كبلينت_نيستينج_حالة_حدّث_بريبروسيسور` | `cpplint.NestingState.UpdatePreprocessor` | دالة |
| `كبلينت_نيستينج_حالة_سين_افتح_براك` | `cpplint.NestingState.SeenOpenBrace` | دالة |
| `كبلينت_نيستينج_حالة_ين_اسم_بلوك` | `cpplint.NestingState.InAsmBlock` | دالة |
| `كبلينت_نيستينج_حالة_ين_تيمبلات_ارجومينت_قائمة` | `cpplint.NestingState.InTemplateArgumentList` | دالة |
| `كبلينت_نيستينج_حالة_ين_كلاس_ديكلاراتيون` | `cpplint.NestingState.InClassDeclaration` | دالة |
| `كبلينت_نيستينج_حالة_ين_ناميسباك_بودي` | `cpplint.NestingState.InNamespaceBody` | دالة |
| `كبلينت_نيستينج_حالة_ين_يكستيرن_C` | `cpplint.NestingState.InExternC` | دالة |
| `كبلينت_نيستينج_حالة_ينيرموست_كلاس` | `cpplint.NestingState.InnermostClass` | دالة |
| `كبلينت_هل_اوت_من_سطر_ميثود_ديفينيتيون` | `cpplint.IsOutOfLineMethodDefinition` | دالة |
| `كبلينت_هل_بلانك_سطر` | `cpplint.IsBlankLine` | دالة |
| `كبلينت_هل_بلوك_ين_اسم_سباك` | `cpplint.IsBlockInNameSpace` | دالة |
| `كبلينت_هل_خطأ_سوبريسيد_حسب_نولينت` | `cpplint.IsErrorSuppressedByNolint` | دالة |
| `كبلينت_هل_ديريفيد_فونكتيون` | `cpplint.IsDerivedFunction` | دالة |
| `كبلينت_هل_ديكلتيب` | `cpplint.IsDecltype` | دالة |
| `كبلينت_هل_فوروارد_كلاس_ديكلاراتيون` | `cpplint.IsForwardClassDeclaration` | دالة |
| `كبلينت_هل_كب_نص` | `cpplint.IsCppString` | دالة |
| `كبلينت_هل_ماكرو_ديفينيتيون` | `cpplint.IsMacroDefinition` | دالة |
| `كبلينت_هل_هيدير_يكستينسيون` | `cpplint.IsHeaderExtension` | دالة |
| `كبلينت_هل_ينيتياليزير_قائمة` | `cpplint.IsInitializerList` | دالة |
| `كبلينت_يكسبيكتينج_فونكتيون_ارجس` | `cpplint.ExpectingFunctionArgs` | دالة |
