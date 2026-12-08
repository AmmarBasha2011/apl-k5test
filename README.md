# مكتبة k5test للغة APL

مكتبة k5test للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `k5test`.

## التثبيت

```
عمار مكتبة تحميل k5test
```

أو من داخل مشروعك:

```apl
استورد k5test
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `k5test`، فلازم تكون متسطبة:

```
pip install k5test
```

## الكلمات اللي بتضيفها

**55 عنصراً عربياً** (الدوال: 55، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ك_5_تيست_ريلم_K_5_ريلم` | `k5test.realm.K5Realm` | دالة |
| `ك_5_تيست_ريلم_K_5_ريلم_إنشاء_كدب` | `k5test.realm.K5Realm.create_kdb` | دالة |
| `ك_5_تيست_ريلم_K_5_ريلم_إيقاف` | `k5test.realm.K5Realm.stop` | دالة |
| `ك_5_تيست_ريلم_K_5_ريلم_إيقاف_كادميند` | `k5test.realm.K5Realm.stop_kadmind` | دالة |
| `ك_5_تيست_ريلم_K_5_ريلم_إيقاف_كدك` | `k5test.realm.K5Realm.stop_kdc` | دالة |
| `ك_5_تيست_ريلم_K_5_ريلم_ادبرينك` | `k5test.realm.K5Realm.addprinc` | دالة |
| `ك_5_تيست_ريلم_K_5_ريلم_باسورد` | `k5test.realm.K5Realm.password` | دالة |
| `ك_5_تيست_ريلم_K_5_ريلم_بدء_كادميند` | `k5test.realm.K5Realm.start_kadmind` | دالة |
| `ك_5_تيست_ريلم_K_5_ريلم_بدء_كدك` | `k5test.realm.K5Realm.start_kdc` | دالة |
| `ك_5_تيست_ريلم_K_5_ريلم_بريب_كادمين` | `k5test.realm.K5Realm.prep_kadmin` | دالة |
| `ك_5_تيست_ريلم_K_5_ريلم_تشانج_باسورد` | `k5test.realm.K5Realm.change_password` | دالة |
| `ك_5_تيست_ريلم_K_5_ريلم_سبيسيال_ينف` | `k5test.realm.K5Realm.special_env` | دالة |
| `ك_5_تيست_ريلم_K_5_ريلم_سيرفير_بورت` | `k5test.realm.K5Realm.server_port` | دالة |
| `ك_5_تيست_ريلم_K_5_ريلم_شغّل` | `k5test.realm.K5Realm.run` | دالة |
| `ك_5_تيست_ريلم_K_5_ريلم_شغّل_كادمين` | `k5test.realm.K5Realm.run_kadmin` | دالة |
| `ك_5_تيست_ريلم_K_5_ريلم_شغّل_كادمينل` | `k5test.realm.K5Realm.run_kadminl` | دالة |
| `ك_5_تيست_ريلم_K_5_ريلم_كبروب_بورت` | `k5test.realm.K5Realm.kprop_port` | دالة |
| `ك_5_تيست_ريلم_K_5_ريلم_كليست` | `k5test.realm.K5Realm.klist` | دالة |
| `ك_5_تيست_ريلم_K_5_ريلم_كليست_كيتاب` | `k5test.realm.K5Realm.klist_keytab` | دالة |
| `ك_5_تيست_ريلم_K_5_ريلم_كيل_دايمونس` | `k5test.realm.K5Realm.kill_daemons` | دالة |
| `ك_5_تيست_ريلم_K_5_ريلم_كينيت` | `k5test.realm.K5Realm.kinit` | دالة |
| `ك_5_تيست_ريلم_K_5_ريلم_يكستراكت_كيتاب` | `k5test.realm.K5Realm.extract_keytab` | دالة |
| `ك_5_تيست_ريلم_MIT_ريلم` | `k5test.realm.MITRealm` | دالة |
| `ك_5_تيست_ريلم_MIT_ريلم_إنشاء_كدب` | `k5test.realm.MITRealm.create_kdb` | دالة |
| `ك_5_تيست_ريلم_MIT_ريلم_ادبرينك` | `k5test.realm.MITRealm.addprinc` | دالة |
| `ك_5_تيست_ريلم_MIT_ريلم_بدء_كادميند` | `k5test.realm.MITRealm.start_kadmind` | دالة |
| `ك_5_تيست_ريلم_MIT_ريلم_بدء_كدك` | `k5test.realm.MITRealm.start_kdc` | دالة |
| `ك_5_تيست_ريلم_MIT_ريلم_بريب_كادمين` | `k5test.realm.MITRealm.prep_kadmin` | دالة |
| `ك_5_تيست_ريلم_MIT_ريلم_تشانج_باسورد` | `k5test.realm.MITRealm.change_password` | دالة |
| `ك_5_تيست_ريلم_MIT_ريلم_شغّل_كادمين` | `k5test.realm.MITRealm.run_kadmin` | دالة |
| `ك_5_تيست_ريلم_MIT_ريلم_شغّل_كادمينل` | `k5test.realm.MITRealm.run_kadminl` | دالة |
| `ك_5_تيست_ريلم_MIT_ريلم_كليست` | `k5test.realm.MITRealm.klist` | دالة |
| `ك_5_تيست_ريلم_MIT_ريلم_كليست_كيتاب` | `k5test.realm.MITRealm.klist_keytab` | دالة |
| `ك_5_تيست_ريلم_MIT_ريلم_كينيت` | `k5test.realm.MITRealm.kinit` | دالة |
| `ك_5_تيست_ريلم_MIT_ريلم_يكستراكت_كيتاب` | `k5test.realm.MITRealm.extract_keytab` | دالة |
| `ك_5_تيست_ريلم_هيمدال_ريلم` | `k5test.realm.HeimdalRealm` | دالة |
| `ك_5_تيست_ريلم_هيمدال_ريلم_إنشاء_كدب` | `k5test.realm.HeimdalRealm.create_kdb` | دالة |
| `ك_5_تيست_ريلم_هيمدال_ريلم_ادبرينك` | `k5test.realm.HeimdalRealm.addprinc` | دالة |
| `ك_5_تيست_ريلم_هيمدال_ريلم_بدء_كادميند` | `k5test.realm.HeimdalRealm.start_kadmind` | دالة |
| `ك_5_تيست_ريلم_هيمدال_ريلم_بدء_كدك` | `k5test.realm.HeimdalRealm.start_kdc` | دالة |
| `ك_5_تيست_ريلم_هيمدال_ريلم_بريب_كادمين` | `k5test.realm.HeimdalRealm.prep_kadmin` | دالة |
| `ك_5_تيست_ريلم_هيمدال_ريلم_تشانج_باسورد` | `k5test.realm.HeimdalRealm.change_password` | دالة |
| `ك_5_تيست_ريلم_هيمدال_ريلم_شغّل_كادمين` | `k5test.realm.HeimdalRealm.run_kadmin` | دالة |
| `ك_5_تيست_ريلم_هيمدال_ريلم_شغّل_كادمينل` | `k5test.realm.HeimdalRealm.run_kadminl` | دالة |
| `ك_5_تيست_ريلم_هيمدال_ريلم_كليست` | `k5test.realm.HeimdalRealm.klist` | دالة |
| `ك_5_تيست_ريلم_هيمدال_ريلم_كليست_كيتاب` | `k5test.realm.HeimdalRealm.klist_keytab` | دالة |
| `ك_5_تيست_ريلم_هيمدال_ريلم_كينيت` | `k5test.realm.HeimdalRealm.kinit` | دالة |
| `ك_5_تيست_ريلم_هيمدال_ريلم_يكستراكت_كيتاب` | `k5test.realm.HeimdalRealm.extract_keytab` | دالة |
| `ك_5_تيست_ونيت_جسابي_يكستينسيون_تيست` | `k5test.unit.gssapi_extension_test` | دالة |
| `ك_5_تيست_ونيت_كرب_بروفيدير_تيست` | `k5test.unit.krb_provider_test` | دالة |
| `ك_5_تيست_ونيت_كرب_بلوجين_تيست` | `k5test.unit.krb_plugin_test` | دالة |
| `ك_5_تيست_ونيت_كرب_مينفيرسيون_تيست` | `k5test.unit.krb_minversion_test` | دالة |
| `ك_5_تيست_ونيت_كيربيروس_تيست_كاس` | `k5test.unit.KerberosTestCase` | دالة |
| `ك_5_تيست_ونيت_كيربيروس_تيست_كاس_تير_دون_كلاس` | `k5test.unit.KerberosTestCase.tearDownClass` | دالة |
| `ك_5_تيست_ونيت_كيربيروس_تيست_كاس_ضبط_وب_كلاس` | `k5test.unit.KerberosTestCase.setUpClass` | دالة |
