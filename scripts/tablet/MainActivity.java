package local.mom.tablet;

import android.app.Activity;
import android.os.Bundle;
import android.view.View;
import android.webkit.*;
import java.io.*;
import java.util.*;

public class MainActivity extends Activity {
    private WebView web;
    private static final String ROOT = "https://appassets.androidplatform.net/";
    private static final Set<String> files = new HashSet<>(Arrays.asList(
        "index.html","wasm_exec.js","tablet.js","magic.wasm"));
    @Override public void onCreate(Bundle state) {
        super.onCreate(state);
        web = new WebView(this);
        WebSettings settings = web.getSettings();
        settings.setJavaScriptEnabled(true);
        settings.setDomStorageEnabled(true);
        settings.setAllowFileAccess(false);
        settings.setAllowContentAccess(false);
        web.setWebChromeClient(new WebChromeClient());
        web.setWebViewClient(new WebViewClient() {
            @Override public WebResourceResponse shouldInterceptRequest(WebView view,WebResourceRequest req){
                String url = req.getUrl().toString();
                if (url.startsWith(ROOT)) {
                    String name=url.substring(ROOT.length());
                    if(files.contains(name)) try {
                        String mime=name.endsWith(".wasm")?"application/wasm":
                            name.endsWith(".js")?"text/javascript":"text/html";
                        return new WebResourceResponse(mime,null,getAssets().open(name));
                    } catch(IOException ignored) {}
                }
                return new WebResourceResponse("text/plain","UTF-8",null);
            }
            @Override public boolean shouldOverrideUrlLoading(WebView v,WebResourceRequest r){return true;}
        });
        setContentView(web);
        web.loadUrl(ROOT+"index.html");
    }
    @Override public void onWindowFocusChanged(boolean focus) {
        super.onWindowFocusChanged(focus);
        if(focus) web.setSystemUiVisibility(View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY |
            View.SYSTEM_UI_FLAG_HIDE_NAVIGATION | View.SYSTEM_UI_FLAG_FULLSCREEN);
    }
    @Override protected void onPause(){web.onPause();super.onPause();}
    @Override protected void onResume(){super.onResume();web.onResume();}
    @Override protected void onDestroy(){web.destroy();super.onDestroy();}
}
