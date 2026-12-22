package com.lobato.rolermc;

import android.annotation.SuppressLint;
import android.app.Activity;
import android.content.Intent;
import android.graphics.Color;
import android.net.Uri;
import android.os.Bundle;
import android.os.SystemClock;
import android.webkit.WebResourceRequest;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;

/** Rolê RMC — abre o site do app (atualizado todo dia) numa tela cheia. Criado por lobato.tecnologia. */
public class MainActivity extends Activity {
    static final String HOME = "https://carlinnn-crs.github.io/role-rmc/";
    static final String HOST = "carlinnn-crs.github.io";
    private WebView web;
    private long pausedAt = 0;

    @SuppressLint("SetJavaScriptEnabled")
    @Override
    protected void onCreate(Bundle state) {
        super.onCreate(state);
        web = new WebView(this);
        web.setBackgroundColor(Color.parseColor("#0f0d14"));
        setContentView(web);

        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setCacheMode(WebSettings.LOAD_DEFAULT);
        s.setUserAgentString(s.getUserAgentString() + " RoleRMCApp/1");

        web.setWebViewClient(new WebViewClient() {
            @Override
            public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) {
                Uri u = r.getUrl();
                // Links do próprio app abrem aqui; o resto (WhatsApp, mapas, agenda, sites) abre fora.
                if (HOST.equalsIgnoreCase(u.getHost()) && u.getPath() != null && u.getPath().startsWith("/role-rmc")) return false;
                try { startActivity(new Intent(Intent.ACTION_VIEW, u)); } catch (Exception ignored) {}
                return true;
            }
        });

        if (state != null) web.restoreState(state); else web.loadUrl(HOME);
    }

    @Override protected void onSaveInstanceState(Bundle out) { super.onSaveInstanceState(out); web.saveState(out); }

    @Override protected void onPause() { super.onPause(); pausedAt = SystemClock.elapsedRealtime(); }

    @Override protected void onResume() {
        super.onResume();
        // voltou depois de 30 min: recarrega para pegar a agenda nova
        if (pausedAt > 0 && SystemClock.elapsedRealtime() - pausedAt > 30 * 60 * 1000) web.reload();
    }

    @Override public void onBackPressed() { if (web.canGoBack()) web.goBack(); else super.onBackPressed(); }
}
