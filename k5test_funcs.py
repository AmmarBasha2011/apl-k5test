"""مولّد تلقائياً — مكتبة k5test لـ APL.

مكتبة k5test للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية k5test، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

K5TEST_FUNCS = {
    "ك_5_تيست_ريلم_K_5_ريلم": "k5test.realm.K5Realm",
    "ك_5_تيست_ريلم_K_5_ريلم_إنشاء_كدب": "k5test.realm.K5Realm.create_kdb",
    "ك_5_تيست_ريلم_K_5_ريلم_إيقاف": "k5test.realm.K5Realm.stop",
    "ك_5_تيست_ريلم_K_5_ريلم_إيقاف_كادميند": "k5test.realm.K5Realm.stop_kadmind",
    "ك_5_تيست_ريلم_K_5_ريلم_إيقاف_كدك": "k5test.realm.K5Realm.stop_kdc",
    "ك_5_تيست_ريلم_K_5_ريلم_ادبرينك": "k5test.realm.K5Realm.addprinc",
    "ك_5_تيست_ريلم_K_5_ريلم_باسورد": "k5test.realm.K5Realm.password",
    "ك_5_تيست_ريلم_K_5_ريلم_بدء_كادميند": "k5test.realm.K5Realm.start_kadmind",
    "ك_5_تيست_ريلم_K_5_ريلم_بدء_كدك": "k5test.realm.K5Realm.start_kdc",
    "ك_5_تيست_ريلم_K_5_ريلم_بريب_كادمين": "k5test.realm.K5Realm.prep_kadmin",
    "ك_5_تيست_ريلم_K_5_ريلم_تشانج_باسورد": "k5test.realm.K5Realm.change_password",
    "ك_5_تيست_ريلم_K_5_ريلم_سبيسيال_ينف": "k5test.realm.K5Realm.special_env",
    "ك_5_تيست_ريلم_K_5_ريلم_سيرفير_بورت": "k5test.realm.K5Realm.server_port",
    "ك_5_تيست_ريلم_K_5_ريلم_شغّل": "k5test.realm.K5Realm.run",
    "ك_5_تيست_ريلم_K_5_ريلم_شغّل_كادمين": "k5test.realm.K5Realm.run_kadmin",
    "ك_5_تيست_ريلم_K_5_ريلم_شغّل_كادمينل": "k5test.realm.K5Realm.run_kadminl",
    "ك_5_تيست_ريلم_K_5_ريلم_كبروب_بورت": "k5test.realm.K5Realm.kprop_port",
    "ك_5_تيست_ريلم_K_5_ريلم_كليست": "k5test.realm.K5Realm.klist",
    "ك_5_تيست_ريلم_K_5_ريلم_كليست_كيتاب": "k5test.realm.K5Realm.klist_keytab",
    "ك_5_تيست_ريلم_K_5_ريلم_كيل_دايمونس": "k5test.realm.K5Realm.kill_daemons",
    "ك_5_تيست_ريلم_K_5_ريلم_كينيت": "k5test.realm.K5Realm.kinit",
    "ك_5_تيست_ريلم_K_5_ريلم_يكستراكت_كيتاب": "k5test.realm.K5Realm.extract_keytab",
    "ك_5_تيست_ريلم_MIT_ريلم": "k5test.realm.MITRealm",
    "ك_5_تيست_ريلم_MIT_ريلم_إنشاء_كدب": "k5test.realm.MITRealm.create_kdb",
    "ك_5_تيست_ريلم_MIT_ريلم_ادبرينك": "k5test.realm.MITRealm.addprinc",
    "ك_5_تيست_ريلم_MIT_ريلم_بدء_كادميند": "k5test.realm.MITRealm.start_kadmind",
    "ك_5_تيست_ريلم_MIT_ريلم_بدء_كدك": "k5test.realm.MITRealm.start_kdc",
    "ك_5_تيست_ريلم_MIT_ريلم_بريب_كادمين": "k5test.realm.MITRealm.prep_kadmin",
    "ك_5_تيست_ريلم_MIT_ريلم_تشانج_باسورد": "k5test.realm.MITRealm.change_password",
    "ك_5_تيست_ريلم_MIT_ريلم_شغّل_كادمين": "k5test.realm.MITRealm.run_kadmin",
    "ك_5_تيست_ريلم_MIT_ريلم_شغّل_كادمينل": "k5test.realm.MITRealm.run_kadminl",
    "ك_5_تيست_ريلم_MIT_ريلم_كليست": "k5test.realm.MITRealm.klist",
    "ك_5_تيست_ريلم_MIT_ريلم_كليست_كيتاب": "k5test.realm.MITRealm.klist_keytab",
    "ك_5_تيست_ريلم_MIT_ريلم_كينيت": "k5test.realm.MITRealm.kinit",
    "ك_5_تيست_ريلم_MIT_ريلم_يكستراكت_كيتاب": "k5test.realm.MITRealm.extract_keytab",
    "ك_5_تيست_ريلم_هيمدال_ريلم": "k5test.realm.HeimdalRealm",
    "ك_5_تيست_ريلم_هيمدال_ريلم_إنشاء_كدب": "k5test.realm.HeimdalRealm.create_kdb",
    "ك_5_تيست_ريلم_هيمدال_ريلم_ادبرينك": "k5test.realm.HeimdalRealm.addprinc",
    "ك_5_تيست_ريلم_هيمدال_ريلم_بدء_كادميند": "k5test.realm.HeimdalRealm.start_kadmind",
    "ك_5_تيست_ريلم_هيمدال_ريلم_بدء_كدك": "k5test.realm.HeimdalRealm.start_kdc",
    "ك_5_تيست_ريلم_هيمدال_ريلم_بريب_كادمين": "k5test.realm.HeimdalRealm.prep_kadmin",
    "ك_5_تيست_ريلم_هيمدال_ريلم_تشانج_باسورد": "k5test.realm.HeimdalRealm.change_password",
    "ك_5_تيست_ريلم_هيمدال_ريلم_شغّل_كادمين": "k5test.realm.HeimdalRealm.run_kadmin",
    "ك_5_تيست_ريلم_هيمدال_ريلم_شغّل_كادمينل": "k5test.realm.HeimdalRealm.run_kadminl",
    "ك_5_تيست_ريلم_هيمدال_ريلم_كليست": "k5test.realm.HeimdalRealm.klist",
    "ك_5_تيست_ريلم_هيمدال_ريلم_كليست_كيتاب": "k5test.realm.HeimdalRealm.klist_keytab",
    "ك_5_تيست_ريلم_هيمدال_ريلم_كينيت": "k5test.realm.HeimdalRealm.kinit",
    "ك_5_تيست_ريلم_هيمدال_ريلم_يكستراكت_كيتاب": "k5test.realm.HeimdalRealm.extract_keytab",
    "ك_5_تيست_ونيت_جسابي_يكستينسيون_تيست": "k5test.unit.gssapi_extension_test",
    "ك_5_تيست_ونيت_كرب_بروفيدير_تيست": "k5test.unit.krb_provider_test",
    "ك_5_تيست_ونيت_كرب_بلوجين_تيست": "k5test.unit.krb_plugin_test",
    "ك_5_تيست_ونيت_كرب_مينفيرسيون_تيست": "k5test.unit.krb_minversion_test",
    "ك_5_تيست_ونيت_كيربيروس_تيست_كاس": "k5test.unit.KerberosTestCase",
    "ك_5_تيست_ونيت_كيربيروس_تيست_كاس_تير_دون_كلاس": "k5test.unit.KerberosTestCase.tearDownClass",
    "ك_5_تيست_ونيت_كيربيروس_تيست_كاس_ضبط_وب_كلاس": "k5test.unit.KerberosTestCase.setUpClass",
}

K5TEST_CONSTS = {
}

IMPORT_MODULES = ['k5test', 'k5test.realm', 'k5test.unit']
IMPORT_CHECK = r"(?<![\w.])(?:k5test)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

K5TEST_HELP = [
    "# k5test - مكتبة k5test للغة APL",
]

_K5TEST_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _k5test_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in K5TEST_CONSTS:
        return K5TEST_CONSTS[word]
    if word in K5TEST_FUNCS:
        return K5TEST_FUNCS[word] + (open_paren or "")
    return match.group(0)


def K5TEST_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _K5TEST_TOKEN.sub(_k5test_replace, text)
