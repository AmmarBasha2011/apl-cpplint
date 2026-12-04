"""مولّد تلقائياً — مكتبة cpplint لـ APL.

مكتبة cpplint للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cpplint، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CPPLINT_FUNCS = {
    "كبلينت_أغلق_يكسبريسيون": "cpplint.CloseExpression",
    "كبلينت_احذف_مولتي_سطر_كومينتس": "cpplint.RemoveMultiLineComments",
    "كبلينت_احذف_مولتي_سطر_كومينتس_فروم_مدى": "cpplint.RemoveMultiLineCommentsFromRange",
    "كبلينت_اعكس_أغلق_يكسبريسيون": "cpplint.ReverseCloseExpression",
    "كبلينت_بارس_ارجومينتس": "cpplint.ParseArguments",
    "كبلينت_بارس_نولينت_سوبريسيونس": "cpplint.ParseNolintSuppressions",
    "كبلينت_بروسيس_إعداد_وفيريديس": "cpplint.ProcessConfigOverrides",
    "كبلينت_بروسيس_تضمين_وردير_خيار": "cpplint.ProcessIncludeOrderOption",
    "كبلينت_بروسيس_جلوبال_سوبريسيونس": "cpplint.ProcessGlobalSuppressions",
    "كبلينت_بروسيس_سطر": "cpplint.ProcessLine",
    "كبلينت_بروسيس_ملف": "cpplint.ProcessFile",
    "كبلينت_بروسيس_ملف_بيانات": "cpplint.ProcessFileData",
    "كبلينت_بروسيس_هب_هيديرس_خيار": "cpplint.ProcessHppHeadersOption",
    "كبلينت_بروسيس_يكستينسيونس_خيار": "cpplint.ProcessExtensionsOption",
    "كبلينت_برينت_فيرسيون": "cpplint.PrintVersion",
    "كبلينت_برينت_كاتيجوريس": "cpplint.PrintCategories",
    "كبلينت_برينت_وساج": "cpplint.PrintUsage",
    "كبلينت_تشيك_C_ستيل_كاست": "cpplint.CheckCStyleCast",
    "كبلينت_تشيك_الت_توكينس": "cpplint.CheckAltTokens",
    "كبلينت_تشيك_بارينثيسيس_سباسينج": "cpplint.CheckParenthesisSpacing",
    "كبلينت_تشيك_براسيس": "cpplint.CheckBraces",
    "كبلينت_تشيك_براسيس_سباسينج": "cpplint.CheckBracesSpacing",
    "كبلينت_تشيك_برينتف": "cpplint.CheckPrintf",
    "كبلينت_تشيك_بوسيكس_ثريدينج": "cpplint.CheckPosixThreading",
    "كبلينت_تشيك_تريلينج_سيميكولون": "cpplint.CheckTrailingSemicolon",
    "كبلينت_تشيك_تشيك": "cpplint.CheckCheck",
    "كبلينت_تشيك_تضمين_سطر": "cpplint.CheckIncludeLine",
    "كبلينت_تشيك_جلوبال_ستاتيك": "cpplint.CheckGlobalStatic",
    "كبلينت_تشيك_ريدوندانت_فيرتوال": "cpplint.CheckRedundantVirtual",
    "كبلينت_تشيك_ريدوندانت_وفيريد_ور_فينال": "cpplint.CheckRedundantOverrideOrFinal",
    "كبلينت_تشيك_سباسينج": "cpplint.CheckSpacing",
    "كبلينت_تشيك_سباسينج_فور_فونكتيون_استدعاء": "cpplint.CheckSpacingForFunctionCall",
    "كبلينت_تشيك_ستيل": "cpplint.CheckStyle",
    "كبلينت_تشيك_سيكتيون_سباسينج": "cpplint.CheckSectionSpacing",
    "كبلينت_تشيك_عنصر_يندينتاتيون_ين_ناميسباك": "cpplint.CheckItemIndentationInNamespace",
    "كبلينت_تشيك_فاصلة_سباسينج": "cpplint.CheckCommaSpacing",
    "كبلينت_تشيك_فلوج_ارجومينتس": "cpplint.CheckVlogArguments",
    "كبلينت_تشيك_فور_باد_تشاراكتيرس": "cpplint.CheckForBadCharacters",
    "كبلينت_تشيك_فور_تضمين_وهات_ياو_وس": "cpplint.CheckForIncludeWhatYouUse",
    "كبلينت_تشيك_فور_فونكتيون_لينجثس": "cpplint.CheckForFunctionLengths",
    "كبلينت_تشيك_فور_كوبيريغت": "cpplint.CheckForCopyright",
    "كبلينت_تشيك_فور_مولتيلين_كومينتس_اند_سترينجس": "cpplint.CheckForMultilineCommentsAndStrings",
    "كبلينت_تشيك_فور_ناميسباك_يندينتاتيون": "cpplint.CheckForNamespaceIndentation",
    "كبلينت_تشيك_فور_نون_ستاندارد_كونستروكتس": "cpplint.CheckForNonStandardConstructs",
    "كبلينت_تشيك_فور_نون_كونست_ريفيرينك": "cpplint.CheckForNonConstReference",
    "كبلينت_تشيك_فور_نيولين_عند_EOF": "cpplint.CheckForNewlineAtEOF",
    "كبلينت_تشيك_فور_هيدير_جوارد": "cpplint.CheckForHeaderGuard",
    "كبلينت_تشيك_كاستس": "cpplint.CheckCasts",
    "كبلينت_تشيك_كومينت": "cpplint.CheckComment",
    "كبلينت_تشيك_لانجواج": "cpplint.CheckLanguage",
    "كبلينت_تشيك_ماك_زوج_وسيس_ديدوكتيون": "cpplint.CheckMakePairUsesDeduction",
    "كبلينت_تشيك_هيدير_ملف_ينكلوديد": "cpplint.CheckHeaderFileIncluded",
    "كبلينت_تشيك_وبيراتور_سباسينج": "cpplint.CheckOperatorSpacing",
    "كبلينت_تشيك_يمبتي_بلوك_بودي": "cpplint.CheckEmptyBlockBody",
    "كبلينت_تشيك_ينفاليد_ينكريمينت": "cpplint.CheckInvalidIncrement",
    "كبلينت_جد_التالي_مولتي_سطر_كومينت_بدء": "cpplint.FindNextMultiLineCommentStart",
    "كبلينت_جد_التالي_مولتي_سطر_كومينت_نهاية": "cpplint.FindNextMultiLineCommentEnd",
    "كبلينت_جد_بدء_من_يكسبريسيون_ين_سطر": "cpplint.FindStartOfExpressionInLine",
    "كبلينت_جد_تشيك_ماكرو": "cpplint.FindCheckMacro",
    "كبلينت_جد_نهاية_من_يكسبريسيون_ين_سطر": "cpplint.FindEndOfExpressionInLine",
    "كبلينت_جلب_بريفياوس_نون_بلانك_سطر": "cpplint.GetPreviousNonBlankLine",
    "كبلينت_جلب_سطر_ويدث": "cpplint.GetLineWidth",
    "كبلينت_جلب_كل_يكستينسيونس": "cpplint.GetAllExtensions",
    "كبلينت_جلب_نون_هيدير_يكستينسيونس": "cpplint.GetNonHeaderExtensions",
    "كبلينت_جلب_هيدير_جوارد_CPP_فاريابل": "cpplint.GetHeaderGuardCPPVariable",
    "كبلينت_جلب_هيدير_يكستينسيونس": "cpplint.GetHeaderExtensions",
    "كبلينت_جلب_يندينت_ليفيل": "cpplint.GetIndentLevel",
    "كبلينت_خطأ": "cpplint.Error",
    "كبلينت_خطأ_سوبريسيونس": "cpplint.ErrorSuppressions",
    "كبلينت_خطأ_سوبريسيونس_أضف_جلوبال_سوبريسيون": "cpplint.ErrorSuppressions.AddGlobalSuppression",
    "كبلينت_خطأ_سوبريسيونس_أضف_سطر_سوبريسيون": "cpplint.ErrorSuppressions.AddLineSuppression",
    "كبلينت_خطأ_سوبريسيونس_امسح": "cpplint.ErrorSuppressions.Clear",
    "كبلينت_خطأ_سوبريسيونس_بدء_بلوك_سوبريسيون": "cpplint.ErrorSuppressions.StartBlockSuppression",
    "كبلينت_خطأ_سوبريسيونس_جلب_افتح_بلوك_بدء": "cpplint.ErrorSuppressions.GetOpenBlockStart",
    "كبلينت_خطأ_سوبريسيونس_نهاية_بلوك_سوبريسيون": "cpplint.ErrorSuppressions.EndBlockSuppression",
    "كبلينت_خطأ_سوبريسيونس_هل_سوبريسيد": "cpplint.ErrorSuppressions.IsSuppressed",
    "كبلينت_خطأ_سوبريسيونس_يملك_افتح_بلوك": "cpplint.ErrorSuppressions.HasOpenBlock",
    "كبلينت_ريبلاك_التيرنات_توكينس": "cpplint.ReplaceAlternateTokens",
    "كبلينت_ريسيت_نولينت_سوبريسيونس": "cpplint.ResetNolintSuppressions",
    "كبلينت_شاولد_تشيك_ناميسباك_يندينتاتيون": "cpplint.ShouldCheckNamespaceIndentation",
    "كبلينت_علم_كسكس_هيديرس": "cpplint.FlagCxxHeaders",
    "كبلينت_فيليس_بيلونج_إلى_سام_مودول": "cpplint.FilesBelongToSameModule",
    "كبلينت_كلينس_راو_سترينجس": "cpplint.CleanseRawStrings",
    "كبلينت_كلينس_كومينتس": "cpplint.CleanseComments",
    "كبلينت_كلينسيد_أسطر": "cpplint.CleansedLines",
    "كبلينت_كلينسيد_أسطر_نوم_أسطر": "cpplint.CleansedLines.NumLines",
    "كبلينت_مسار_قسّم_إلى_قائمة": "cpplint.PathSplitToList",
    "كبلينت_ملف_معلومات": "cpplint.FileInfo",
    "كبلينت_ملف_معلومات_أساس_اسم": "cpplint.FileInfo.BaseName",
    "كبلينت_ملف_معلومات_ريبوسيتوري_اسم": "cpplint.FileInfo.RepositoryName",
    "كبلينت_ملف_معلومات_فول_اسم": "cpplint.FileInfo.FullName",
    "كبلينت_ملف_معلومات_قسّم": "cpplint.FileInfo.Split",
    "كبلينت_ملف_معلومات_نو_يكستينسيون": "cpplint.FileInfo.NoExtension",
    "كبلينت_ملف_معلومات_هل_ساورك": "cpplint.FileInfo.IsSource",
    "كبلينت_ملف_معلومات_يكستينسيون": "cpplint.FileInfo.Extension",
    "كبلينت_مين": "cpplint.main",
    "كبلينت_نيستينج_حالة": "cpplint.NestingState",
    "كبلينت_نيستينج_حالة_حدّث": "cpplint.NestingState.Update",
    "كبلينت_نيستينج_حالة_حدّث_بريبروسيسور": "cpplint.NestingState.UpdatePreprocessor",
    "كبلينت_نيستينج_حالة_سين_افتح_براك": "cpplint.NestingState.SeenOpenBrace",
    "كبلينت_نيستينج_حالة_ين_اسم_بلوك": "cpplint.NestingState.InAsmBlock",
    "كبلينت_نيستينج_حالة_ين_تيمبلات_ارجومينت_قائمة": "cpplint.NestingState.InTemplateArgumentList",
    "كبلينت_نيستينج_حالة_ين_كلاس_ديكلاراتيون": "cpplint.NestingState.InClassDeclaration",
    "كبلينت_نيستينج_حالة_ين_ناميسباك_بودي": "cpplint.NestingState.InNamespaceBody",
    "كبلينت_نيستينج_حالة_ين_يكستيرن_C": "cpplint.NestingState.InExternC",
    "كبلينت_نيستينج_حالة_ينيرموست_كلاس": "cpplint.NestingState.InnermostClass",
    "كبلينت_هل_اوت_من_سطر_ميثود_ديفينيتيون": "cpplint.IsOutOfLineMethodDefinition",
    "كبلينت_هل_بلانك_سطر": "cpplint.IsBlankLine",
    "كبلينت_هل_بلوك_ين_اسم_سباك": "cpplint.IsBlockInNameSpace",
    "كبلينت_هل_خطأ_سوبريسيد_حسب_نولينت": "cpplint.IsErrorSuppressedByNolint",
    "كبلينت_هل_ديريفيد_فونكتيون": "cpplint.IsDerivedFunction",
    "كبلينت_هل_ديكلتيب": "cpplint.IsDecltype",
    "كبلينت_هل_فوروارد_كلاس_ديكلاراتيون": "cpplint.IsForwardClassDeclaration",
    "كبلينت_هل_كب_نص": "cpplint.IsCppString",
    "كبلينت_هل_ماكرو_ديفينيتيون": "cpplint.IsMacroDefinition",
    "كبلينت_هل_هيدير_يكستينسيون": "cpplint.IsHeaderExtension",
    "كبلينت_هل_ينيتياليزير_قائمة": "cpplint.IsInitializerList",
    "كبلينت_يكسبيكتينج_فونكتيون_ارجس": "cpplint.ExpectingFunctionArgs",
}

CPPLINT_CONSTS = {
}

IMPORT_MODULES = ['cpplint']
IMPORT_CHECK = r"(?<![\w.])(?:cpplint)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CPPLINT_HELP = [
    "# cpplint - مكتبة cpplint للغة APL",
]

_CPPLINT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cpplint_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CPPLINT_CONSTS:
        return CPPLINT_CONSTS[word]
    if word in CPPLINT_FUNCS:
        return CPPLINT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CPPLINT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CPPLINT_TOKEN.sub(_cpplint_replace, text)
