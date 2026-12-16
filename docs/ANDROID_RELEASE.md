# Android Release kurulumu

Bu depo, `main` dalına her yeni kod gönderildiğinde imzalı Android APK üretir ve GitHub **Releases** bölümüne ekler.

## İlk kurulum: imzalama anahtarı

1. Release imzalama anahtarı olan `taskale-release.jks` dosyasını güvenli bir yerde saklayın. Kaybolursa aynı uygulamanın üzerine güncelleme yüklemek mümkün olmayabilir.
2. Windows PowerShell'de JKS dosyasını Base64'e çevirip panoya kopyalayın:

   ```powershell
   [Convert]::ToBase64String([IO.File]::ReadAllBytes("$HOME\Downloads\taskale-release.jks")) | Set-Clipboard
   ```

3. GitHub deposunda **Settings → Secrets and variables → Actions → New repository secret** bölümüne gidin.
4. Aşağıdaki dört Actions Secret'ı oluşturun:
   - `ANDROID_KEYSTORE_BASE64`: Panoya kopyalanan Base64 değeri.
   - `ANDROID_KEYSTORE_PASSWORD`: JKS dosyasının parolası.
   - `ANDROID_KEY_ALIAS`: `taskale-release`.
   - `ANDROID_KEY_PASSWORD`: Anahtar parolası.

## Yeni APK nereden indirilir?

- `main` dalına yeni bir değişiklik geldikten sonra **Actions** sekmesinde `Android Release` iş akışının tamamlanmasını bekleyin.
- Ardından deponun **Releases** bölümünü açın.
- En son sürümün `Assets` alanındaki `app-release.apk` dosyasını Android telefona indirin ve kurun.

Her yayın için Android `versionCode` otomatik artırılır. Aynı imza anahtarı korunduğu sürece yeni APK, önceki sürümün üzerine kurulabilir.

## Güvenlik

JKS dosyasını, parolaları veya Base64 değerini kaynak kod deposuna, issue'lara ya da herkese açık mesajlara eklemeyin. JKS dosyasının çevrimdışı yedeğini saklayın.
