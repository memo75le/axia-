
/**
 * AXIA IMPERIUM KIMIA — MainActivity
 *
 * Author  : LESSIKA DELUI-LOGICK
 * License : Digital Private Property
 * © 2025 AXIA Global Labs — Tous droits réservés
 *
 * Ce code source est la propriété exclusive de LESSIKA DELUI-LOGICK.
 * Toute reproduction, distribution ou utilisation non autorisée est
 * strictement interdite et constitue une violation des droits d'auteur.
 */
package com.axia.imperium.kimia;

import android.os.Bundle;
import android.view.WindowManager;
import com.facebook.react.ReactActivity;
import com.facebook.react.ReactActivityDelegate;
import com.facebook.react.defaults.DefaultNewArchitectureEntryPoint;
import com.facebook.react.defaults.DefaultReactActivityDelegate;
import org.devio.rn.splashscreen.SplashScreen;

public class MainActivity extends ReactActivity {

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        // Show splash screen
        SplashScreen.show(this, R.style.SplashTheme);
        super.onCreate(savedInstanceState);

        // Prevent screenshots for security
        getWindow().setFlags(
            WindowManager.LayoutParams.FLAG_SECURE,
            WindowManager.LayoutParams.FLAG_SECURE
        );
    }

    @Override
    protected String getMainComponentName() {
        return "AxiaImperiumKimia";
    }

    @Override
    protected ReactActivityDelegate createReactActivityDelegate() {
        return new DefaultReactActivityDelegate(
            this,
            getMainComponentName(),
            DefaultNewArchitectureEntryPoint.getFabricEnabled()
        );
    }
}
