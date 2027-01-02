package com.yasinullah.rijalulhadith;

import android.annotation.SuppressLint;
import android.app.Activity;
import android.content.ClipData;
import android.content.ClipboardManager;
import android.content.Context;
import android.content.Intent;
import android.content.res.AssetFileDescriptor;
import android.graphics.Color;
import android.graphics.Insets;
import android.net.ConnectivityManager;
import android.net.Network;
import android.net.NetworkCapabilities;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.os.Handler;
import android.os.Looper;
import android.util.TypedValue;
import android.view.Gravity;
import android.view.View;
import android.view.WindowInsets;
import android.view.WindowInsetsController;
import android.view.WindowManager;
import android.webkit.CookieManager;
import android.webkit.ValueCallback;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceError;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.Button;
import android.widget.FrameLayout;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.TextView;
import android.widget.Toast;

import java.io.IOException;
import java.io.InputStream;
import java.io.PrintWriter;
import java.io.StringWriter;
import java.util.HashMap;
import java.util.Locale;
import java.util.Map;

public class MainActivity extends Activity {
    private static final String BUNDLED_HOST = "appassets.androidplatform.net";
    private static final String BUNDLED_ORIGIN = "https://" + BUNDLED_HOST;
    private static final String LIVE_HOST = "yasinullah.github.io";
    private static final int FILE_CHOOSER_REQUEST_CODE = 1001;

    private FrameLayout rootLayout;
    private WebView webView;
    private LinearLayout errorOverlay;
    private TextView errorMessageView;
    private String lastErrorDetails = "";
    private boolean mainFrameFailed = false;
    private int coldStartRetries = 0;
    private final Handler uiHandler = new Handler(Looper.getMainLooper());
    private ValueCallback<Uri[]> filePathCallback;
    private long lastBackPress = 0L;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        try {
            initApp(savedInstanceState);
        } catch (Throwable t) {
            showStartupError(t);
        }
    }

    private String getFlavorStartUrl() {
        return BuildConfig.START_URL;
    }

    @SuppressLint("SetJavaScriptEnabled")
    private void initApp(Bundle savedInstanceState) {
        try {
            getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        } catch (Throwable ignored) {
        }

        rootLayout = new FrameLayout(this);
        rootLayout.setBackgroundColor(Color.parseColor("#f6f8f7"));

        webView = new WebView(this);
        webView.setBackgroundColor(Color.parseColor("#f6f8f7"));
        rootLayout.addView(webView, new FrameLayout.LayoutParams(
                FrameLayout.LayoutParams.MATCH_PARENT,
                FrameLayout.LayoutParams.MATCH_PARENT
        ));

        buildErrorOverlay();
        setContentView(rootLayout);

        applySafeInsets();
        rootLayout.post(() -> {
            hideSystemBars();
            applySafeInsets();
        });

        try {
            CookieManager cookieManager = CookieManager.getInstance();
            cookieManager.setAcceptCookie(true);
            cookieManager.setAcceptThirdPartyCookies(webView, true);
        } catch (Throwable ignored) {
        }

        WebSettings settings = webView.getSettings();
        settings.setJavaScriptEnabled(true);
        settings.setDomStorageEnabled(true);
        settings.setDatabaseEnabled(true);
        settings.setAllowFileAccess(false);
        settings.setAllowFileAccessFromFileURLs(false);
        settings.setAllowUniversalAccessFromFileURLs(false);
        settings.setAllowContentAccess(true);
        settings.setCacheMode(WebSettings.LOAD_DEFAULT);
        settings.setMixedContentMode(WebSettings.MIXED_CONTENT_NEVER_ALLOW);
        settings.setMediaPlaybackRequiresUserGesture(false);
        settings.setSupportZoom(false);
        settings.setBuiltInZoomControls(false);
        settings.setDisplayZoomControls(false);
        settings.setTextZoom(100);
        settings.setUseWideViewPort(true);
        settings.setLoadWithOverviewMode(true);

        webView.setWebViewClient(new WebViewClient() {
            @Override
            public WebResourceResponse shouldInterceptRequest(WebView view, WebResourceRequest request) {
                if (!BuildConfig.IS_LIVE && request != null && request.getUrl() != null) {
                    Uri url = request.getUrl();
                    if (BUNDLED_HOST.equalsIgnoreCase(url.getHost())) {
                        return handleAssetRequest(url.getPath());
                    }
                }
                return super.shouldInterceptRequest(view, request);
            }

            @Override
            public boolean shouldOverrideUrlLoading(WebView view, WebResourceRequest request) {
                if (request == null || request.getUrl() == null) return false;
                Uri url = request.getUrl();
                String host = url.getHost();
                if (!BuildConfig.IS_LIVE && BUNDLED_HOST.equalsIgnoreCase(host)) {
                    return false;
                }
                if (BuildConfig.IS_LIVE && LIVE_HOST.equalsIgnoreCase(host)) {
                    return false;
                }
                openExternal(url);
                return true;
            }

            @Override
            public void onPageStarted(WebView view, String url, android.graphics.Bitmap favicon) {
                mainFrameFailed = false;
                super.onPageStarted(view, url, favicon);
            }

            @Override
            public void onPageFinished(WebView view, String url) {
                super.onPageFinished(view, url);
                if (!mainFrameFailed && url != null && !url.startsWith("about:") && !url.startsWith("data:")) {
                    coldStartRetries = 0;
                    if (errorOverlay != null) {
                        errorOverlay.setVisibility(View.GONE);
                    }
                    if (BuildConfig.IS_LIVE && isNetworkAvailable()) {
                        try {
                            view.getSettings().setCacheMode(WebSettings.LOAD_DEFAULT);
                        } catch (Throwable ignored) {
                        }
                    }
                }
            }

            @Override
            public void onReceivedError(WebView view, WebResourceRequest request, WebResourceError error) {
                super.onReceivedError(view, request, error);
                if (BuildConfig.IS_LIVE && request != null && request.isForMainFrame()) {
                    int code = error != null ? error.getErrorCode() : -1;
                    if (coldStartRetries < 2 && isRecoverableNetworkError(code)) {
                        coldStartRetries++;
                        try {
                            view.getSettings().setCacheMode(WebSettings.LOAD_CACHE_ELSE_NETWORK);
                        } catch (Throwable ignored) {
                        }
                        long delay = coldStartRetries == 1 ? 350L : 900L;
                        uiHandler.postDelayed(() -> {
                            if (webView != null) {
                                mainFrameFailed = false;
                                webView.loadUrl(getFlavorStartUrl());
                            }
                        }, delay);
                        return;
                    }
                    mainFrameFailed = true;
                    String desc = error != null && error.getDescription() != null
                            ? error.getDescription().toString()
                            : "Unknown network error";
                    String url = request.getUrl() != null ? request.getUrl().toString() : getFlavorStartUrl();
                    showLiveError("URL: " + url + "\nCode: " + code + "\nError: " + desc);
                }
            }

            @Override
            public void onReceivedHttpError(WebView view, WebResourceRequest request, WebResourceResponse errorResponse) {
                super.onReceivedHttpError(view, request, errorResponse);
                if (BuildConfig.IS_LIVE && request != null && request.isForMainFrame() && errorResponse != null) {
                    int status = errorResponse.getStatusCode();
                    if (status >= 400) {
                        mainFrameFailed = true;
                        String reason = errorResponse.getReasonPhrase() != null ? errorResponse.getReasonPhrase() : "HTTP Error";
                        String url = request.getUrl() != null ? request.getUrl().toString() : getFlavorStartUrl();
                        showLiveError("URL: " + url + "\nHTTP: " + status + " " + reason);
                    }
                }
            }
        });

        webView.setWebChromeClient(new WebChromeClient() {
            @Override
            public boolean onShowFileChooser(
                    WebView view,
                    ValueCallback<Uri[]> callback,
                    FileChooserParams fileChooserParams
            ) {
                if (filePathCallback != null) {
                    filePathCallback.onReceiveValue(null);
                }
                filePathCallback = callback;
                try {
                    Intent intent = fileChooserParams.createIntent();
                    startActivityForResult(intent, FILE_CHOOSER_REQUEST_CODE);
                    return true;
                } catch (Throwable t) {
                    filePathCallback = null;
                    return false;
                }
            }
        });

        webView.setDownloadListener((url, userAgent, contentDisposition, mimetype, contentLength) -> {
            try {
                if (url != null && (url.startsWith("http://") || url.startsWith("https://"))) {
                    openExternal(Uri.parse(url));
                }
            } catch (Throwable ignored) {
            }
        });

        applyCacheModeForNetwork();
        if (savedInstanceState != null) {
            webView.restoreState(savedInstanceState);
        } else {
            webView.loadUrl(getFlavorStartUrl());
        }
    }

    private void buildErrorOverlay() {
        errorOverlay = new LinearLayout(this);
        errorOverlay.setOrientation(LinearLayout.VERTICAL);
        errorOverlay.setGravity(Gravity.CENTER);
        errorOverlay.setBackgroundColor(Color.parseColor("#f6f8f7"));
        int pad = dp(24);
        errorOverlay.setPadding(pad, pad, pad, pad);
        errorOverlay.setVisibility(View.GONE);

        TextView title = new TextView(this);
        title.setText("Internet Required for First Launch");
        title.setTextColor(Color.parseColor("#0f172a"));
        title.setTextSize(TypedValue.COMPLEX_UNIT_SP, 20);
        title.setGravity(Gravity.CENTER);
        errorOverlay.addView(title);

        errorMessageView = new TextView(this);
        errorMessageView.setText("This app needs internet for the first launch. Connect and tap Retry.");
        errorMessageView.setTextColor(Color.parseColor("#334155"));
        errorMessageView.setTextSize(TypedValue.COMPLEX_UNIT_SP, 15);
        errorMessageView.setGravity(Gravity.CENTER);
        errorMessageView.setTextIsSelectable(true);
        LinearLayout.LayoutParams msgLp = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT,
                LinearLayout.LayoutParams.WRAP_CONTENT
        );
        msgLp.topMargin = dp(12);
        msgLp.bottomMargin = dp(20);
        errorOverlay.addView(errorMessageView, msgLp);

        LinearLayout buttons = new LinearLayout(this);
        buttons.setOrientation(LinearLayout.HORIZONTAL);
        buttons.setGravity(Gravity.CENTER);

        Button retryBtn = new Button(this);
        retryBtn.setText("Retry");
        retryBtn.setTextColor(Color.WHITE);
        retryBtn.setBackgroundColor(Color.parseColor("#047857"));
        retryBtn.setOnClickListener(v -> {
            coldStartRetries = 0;
            mainFrameFailed = false;
            errorOverlay.setVisibility(View.GONE);
            if (webView != null) {
                applyCacheModeForNetwork();
                webView.loadUrl(getFlavorStartUrl());
            }
        });
        LinearLayout.LayoutParams retryLp = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.WRAP_CONTENT,
                LinearLayout.LayoutParams.WRAP_CONTENT
        );
        retryLp.rightMargin = dp(12);
        buttons.addView(retryBtn, retryLp);

        Button copyBtn = new Button(this);
        copyBtn.setText("Copy Error");
        copyBtn.setOnClickListener(v -> copyToClipboard("Rijal ul Hadith Error", lastErrorDetails));
        buttons.addView(copyBtn);

        errorOverlay.addView(buttons);
        rootLayout.addView(errorOverlay, new FrameLayout.LayoutParams(
                FrameLayout.LayoutParams.MATCH_PARENT,
                FrameLayout.LayoutParams.MATCH_PARENT
        ));
    }

    private void showLiveError(String details) {
        lastErrorDetails = details;
        if (errorOverlay == null || errorMessageView == null) return;
        runOnUiThread(() -> {
            errorMessageView.setText("This app needs internet for the first launch. Connect and tap Retry.");
            errorOverlay.setVisibility(View.VISIBLE);
        });
    }

    private void showStartupError(Throwable t) {
        StringWriter sw = new StringWriter();
        t.printStackTrace(new PrintWriter(sw));
        String trace = sw.toString();

        ScrollView scroll = new ScrollView(this);
        scroll.setBackgroundColor(Color.parseColor("#f6f8f7"));

        LinearLayout layout = new LinearLayout(this);
        layout.setOrientation(LinearLayout.VERTICAL);
        int pad = dp(20);
        layout.setPadding(pad, pad, pad, pad);

        TextView title = new TextView(this);
        title.setText("Startup Error");
        title.setTextColor(Color.parseColor("#b91c1c"));
        title.setTextSize(TypedValue.COMPLEX_UNIT_SP, 20);
        layout.addView(title);

        Button copyBtn = new Button(this);
        copyBtn.setText("Copy Error");
        copyBtn.setOnClickListener(v -> copyToClipboard("Startup Error", trace));
        LinearLayout.LayoutParams btnLp = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.WRAP_CONTENT,
                LinearLayout.LayoutParams.WRAP_CONTENT
        );
        btnLp.topMargin = dp(12);
        btnLp.bottomMargin = dp(12);
        layout.addView(copyBtn, btnLp);

        TextView detail = new TextView(this);
        detail.setText(trace);
        detail.setTextColor(Color.parseColor("#0f172a"));
        detail.setTextSize(TypedValue.COMPLEX_UNIT_SP, 12);
        detail.setTextIsSelectable(true);
        layout.addView(detail);

        scroll.addView(layout);
        setContentView(scroll);
    }

    private void copyToClipboard(String label, String text) {
        try {
            ClipboardManager cm = (ClipboardManager) getSystemService(Context.CLIPBOARD_SERVICE);
            if (cm != null) {
                cm.setPrimaryClip(ClipData.newPlainText(label, text == null ? "" : text));
                Toast.makeText(this, "Error copied", Toast.LENGTH_SHORT).show();
            }
        } catch (Throwable ignored) {
        }
    }

    private int dp(int value) {
        return (int) TypedValue.applyDimension(
                TypedValue.COMPLEX_UNIT_DIP,
                value,
                getResources().getDisplayMetrics()
        );
    }

    private WebResourceResponse handleAssetRequest(String rawPath) {
        String path = rawPath == null ? "" : rawPath;
        while (path.startsWith("/")) path = path.substring(1);
        if (path.startsWith("assets/")) path = path.substring("assets/".length());
        int q = path.indexOf('?');
        if (q >= 0) path = path.substring(0, q);
        int h = path.indexOf('#');
        if (h >= 0) path = path.substring(0, h);
        if (path.isEmpty()) path = "index.html";
        if (path.contains("..")) return null;

        try {
            InputStream stream = getAssets().open(path);
            String mime = guessMime(path);
            String encoding = isTextMime(mime) ? "utf-8" : null;
            Map<String, String> headers = new HashMap<>();
            headers.put("Access-Control-Allow-Origin", BUNDLED_ORIGIN);
            headers.put("Cache-Control", "no-cache");
            try (AssetFileDescriptor afd = getAssets().openFd(path)) {
                long len = afd.getLength();
                if (len > 0) {
                    headers.put("Content-Length", String.valueOf(len));
                }
            } catch (IOException ignored) {
            }
            return new WebResourceResponse(mime, encoding, 200, "OK", headers, stream);
        } catch (IOException e) {
            return null;
        }
    }

    private String guessMime(String path) {
        String low = path.toLowerCase(Locale.ROOT);
        if (low.endsWith(".html") || low.endsWith(".htm")) return "text/html";
        if (low.endsWith(".js") || low.endsWith(".mjs")) return "application/javascript";
        if (low.endsWith(".css")) return "text/css";
        if (low.endsWith(".json") || low.endsWith(".webmanifest")) return "application/json";
        if (low.endsWith(".gz")) return "application/octet-stream";
        if (low.endsWith(".am")) return "text/plain";
        if (low.endsWith(".png")) return "image/png";
        if (low.endsWith(".jpg") || low.endsWith(".jpeg")) return "image/jpeg";
        if (low.endsWith(".svg")) return "image/svg+xml";
        if (low.endsWith(".webp")) return "image/webp";
        if (low.endsWith(".ico")) return "image/x-icon";
        if (low.endsWith(".woff2")) return "font/woff2";
        if (low.endsWith(".woff")) return "font/woff";
        if (low.endsWith(".ttf")) return "font/ttf";
        return "application/octet-stream";
    }

    private boolean isTextMime(String mime) {
        return mime.startsWith("text/")
                || "application/javascript".equals(mime)
                || "application/json".equals(mime)
                || "image/svg+xml".equals(mime);
    }

    private void openExternal(Uri uri) {
        try {
            Intent intent = new Intent(Intent.ACTION_VIEW, uri);
            startActivity(intent);
        } catch (Throwable ignored) {
        }
    }

    private void hideSystemBars() {
        try {
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.P) {
                WindowManager.LayoutParams lp = getWindow().getAttributes();
                lp.layoutInDisplayCutoutMode =
                        WindowManager.LayoutParams.LAYOUT_IN_DISPLAY_CUTOUT_MODE_SHORT_EDGES;
                getWindow().setAttributes(lp);
            }
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.R) {
                getWindow().setDecorFitsSystemWindows(false);
                WindowInsetsController controller = getWindow().getInsetsController();
                if (controller != null) {
                    controller.setSystemBarsBehavior(
                            WindowInsetsController.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE
                    );
                    controller.hide(WindowInsets.Type.statusBars() | WindowInsets.Type.navigationBars());
                }
            } else {
                getWindow().getDecorView().setSystemUiVisibility(
                        View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY
                                | View.SYSTEM_UI_FLAG_FULLSCREEN
                                | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION
                                | View.SYSTEM_UI_FLAG_LAYOUT_STABLE
                                | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN
                                | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION
                );
            }
        } catch (Throwable ignored) {
        }
    }

    private void applySafeInsets() {
        if (rootLayout == null) return;
        try {
            rootLayout.setOnApplyWindowInsetsListener((view, insets) -> {
                int imeBottom = 0;
                try {
                    if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.R) {
                        Insets ime = insets.getInsets(WindowInsets.Type.ime());
                        imeBottom = ime.bottom;
                    } else {
                        int bottom = insets.getSystemWindowInsetBottom();
                        int threshold = dp(120);
                        imeBottom = bottom > threshold ? bottom : 0;
                    }
                } catch (Throwable ignored) {
                }
                view.setPadding(0, 0, 0, imeBottom);
                return insets;
            });
            rootLayout.requestApplyInsets();
        } catch (Throwable ignored) {
        }
    }

    @Override
    protected void onActivityResult(int requestCode, int resultCode, Intent data) {
        super.onActivityResult(requestCode, resultCode, data);
        if (requestCode != FILE_CHOOSER_REQUEST_CODE || filePathCallback == null) return;
        Uri[] results = null;
        try {
            if (resultCode == Activity.RESULT_OK && data != null) {
                if (data.getClipData() != null) {
                    int count = data.getClipData().getItemCount();
                    results = new Uri[count];
                    for (int i = 0; i < count; i++) {
                        results[i] = data.getClipData().getItemAt(i).getUri();
                    }
                } else if (data.getData() != null) {
                    results = new Uri[]{data.getData()};
                }
            }
        } catch (Throwable ignored) {
        }
        filePathCallback.onReceiveValue(results);
        filePathCallback = null;
    }

    private boolean isNetworkAvailable() {
        try {
            ConnectivityManager cm = (ConnectivityManager) getSystemService(Context.CONNECTIVITY_SERVICE);
            if (cm == null) return false;
            Network network = cm.getActiveNetwork();
            if (network == null) return false;
            NetworkCapabilities caps = cm.getNetworkCapabilities(network);
            return caps != null && caps.hasCapability(NetworkCapabilities.NET_CAPABILITY_INTERNET);
        } catch (Throwable ignored) {
            return true;
        }
    }

    private void applyCacheModeForNetwork() {
        try {
            if (webView == null || !BuildConfig.IS_LIVE) return;
            webView.getSettings().setCacheMode(isNetworkAvailable()
                    ? WebSettings.LOAD_DEFAULT
                    : WebSettings.LOAD_CACHE_ELSE_NETWORK);
        } catch (Throwable ignored) {
        }
    }

    private boolean isRecoverableNetworkError(int code) {
        return code == WebViewClient.ERROR_HOST_LOOKUP
                || code == WebViewClient.ERROR_CONNECT
                || code == WebViewClient.ERROR_IO
                || code == WebViewClient.ERROR_TIMEOUT;
    }

    @Override
    protected void onResume() {
        super.onResume();
        applyCacheModeForNetwork();
        if (rootLayout != null) {
            rootLayout.post(this::hideSystemBars);
        } else {
            hideSystemBars();
        }
    }

    @Override
    public void onWindowFocusChanged(boolean hasFocus) {
        super.onWindowFocusChanged(hasFocus);
        if (hasFocus) {
            hideSystemBars();
        }
    }

    @Override
    public void onBackPressed() {
        if (webView != null && !BuildConfig.IS_LIVE) {
            webView.evaluateJavascript(
                    "(function(){var s=document.querySelectorAll('.sheet-backdrop.open');if(s.length){var last=s[s.length-1];last.classList.remove('open');if(!document.querySelector('.sheet-backdrop.open'))document.body.classList.remove('sheet-open');return 'closed';}return 'none';})()",
                    value -> {
                        if ("\"closed\"".equals(value)) return;
                        handleBackOrExit();
                    }
            );
            return;
        }
        handleBackOrExit();
    }

    private void handleBackOrExit() {
        if (webView != null && webView.canGoBack()) {
            webView.goBack();
            return;
        }
        long now = System.currentTimeMillis();
        if (now - lastBackPress < 2000L) {
            finish();
        } else {
            lastBackPress = now;
            Toast.makeText(this, "باہر نکلنے کے لیے دوبارہ دبائیں", Toast.LENGTH_SHORT).show();
        }
    }

    @Override
    protected void onSaveInstanceState(Bundle outState) {
        super.onSaveInstanceState(outState);
        if (webView != null) webView.saveState(outState);
    }

    @Override
    protected void onDestroy() {
        uiHandler.removeCallbacksAndMessages(null);
        if (webView != null) {
            webView.destroy();
            webView = null;
        }
        super.onDestroy();
    }
}
