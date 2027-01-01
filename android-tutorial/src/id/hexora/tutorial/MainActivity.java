package id.hexora.tutorial;

import android.app.Activity;
import android.content.ClipData;
import android.content.ClipboardManager;
import android.graphics.Color;
import android.graphics.Typeface;
import android.graphics.drawable.GradientDrawable;
import android.os.Bundle;
import android.view.Gravity;
import android.view.View;
import android.widget.Button;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.TextView;
import android.widget.Toast;

public final class MainActivity extends Activity {
    private static final int BACKGROUND = Color.rgb(13, 8, 25);
    private static final int CARD = Color.rgb(30, 20, 48);
    private static final int PURPLE = Color.rgb(170, 105, 255);
    private static final int WHITE = Color.rgb(246, 240, 255);
    private static final int MUTED = Color.rgb(199, 185, 219);
    private static final String REPOSITORY =
            "https://github.com/ahmadhabibiiham286-cyber/hexora-ai-assistant";
    private LinearLayout content;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        getWindow().setStatusBarColor(Color.rgb(25, 12, 42));
        getWindow().setNavigationBarColor(BACKGROUND);

        ScrollView scrollView = new ScrollView(this);
        scrollView.setFillViewport(true);
        scrollView.setBackgroundColor(BACKGROUND);
        content = new LinearLayout(this);
        content.setOrientation(LinearLayout.VERTICAL);
        content.setPadding(dp(20), dp(24), dp(20), dp(36));
        scrollView.addView(content);
        setContentView(scrollView);

        addHeader();
        addNotice();
        addSection("1 · Siapkan Termux",
                "Pasang Termux dari F-Droid atau halaman GitHub resmi Termux. Hindari versi "
                        + "lama yang beredar di Play Store. Buka Termux setelah pemasangan.");
        addSection("2 · Perbarui paket",
                "Salin perintah ini ke Termux. Koneksi internet diperlukan untuk mengambil paket.");
        addCommand("Perbarui Termux", "pkg update -y && pkg upgrade -y");
        addSection("3 · Pasang Python dan Git",
                "Python menjalankan Hexora; Git mengambil source code repository.");
        addCommand("Pasang kebutuhan", "pkg install python git -y");
        addSection("4 · Unduh source Hexora",
                "Tutorial ini mengambil versi stabil v1.0.0. Tunggu proses clone selesai.");
        addCommand("Unduh Hexora v1.0.0",
                "git clone --depth 1 --branch v1.0.0 " + REPOSITORY + ".git");
        addCommand("Masuk ke folder proyek", "cd hexora-ai-assistant");
        addSection("5 · Buat environment dan pasang",
                "Jalankan perintah dari folder proyek. Instalasi pertama perlu internet; "
                        + "fitur inti Hexora selanjutnya berjalan offline.");
        addCommand("Buat environment Python",
                "python -m venv .venv && . .venv/bin/activate");
        addCommand("Pasang Hexora", "python -m pip install .");
        addSection("6 · Jalankan dan coba",
                "Setiap kali membuka sesi Termux baru, masuk ke folder proyek dan aktifkan "
                        + "environment sebelum menjalankan Hexora.");
        addCommand("Mulai Hexora", "hexora");
        addCommand("Contoh di dalam Hexora", "/help");
        addCommand("Contoh hitung di dalam Hexora", "/hitung 12 * (4 + 3)");
        addSection("⚡ Salin semua perintah pemasangan",
                "Salin blok ini, tempel sekali di Termux, lalu tunggu sampai prompt Hexora tampil.");
        addCommand("Setup lengkap",
                "pkg update -y && pkg upgrade -y && pkg install python git -y && "
                        + "git clone --depth 1 --branch v1.0.0 " + REPOSITORY
                        + ".git && cd hexora-ai-assistant && python -m venv .venv && "
                        + ". .venv/bin/activate && python -m pip install . && hexora");
        addTroubleshooting();
        addFooter();
    }

    private void addHeader() {
        TextView eyebrow = text("✦ HEXORA AI · PANDUAN ANDROID ✦", 12, PURPLE, true);
        eyebrow.setGravity(Gravity.CENTER);
        content.addView(eyebrow);
        TextView title = text("Temani terminalmu\nbersama Hexora", 30, WHITE, true);
        title.setGravity(Gravity.CENTER);
        title.setPadding(0, dp(12), 0, dp(8));
        content.addView(title);
        TextView subtitle = text("Panduan instalasi resmi komunitas untuk Android + Termux",
                15, MUTED, false);
        subtitle.setGravity(Gravity.CENTER);
        content.addView(subtitle);
        addGap(22);
    }

    private void addNotice() {
        LinearLayout card = card();
        card.addView(text("PENTING · INI APLIKASI PANDUAN", 14, PURPLE, true));
        TextView explanation = text(
                "APK ini berisi tutorial dan tombol salin perintah. APK ini bukan mesin AI "
                        + "Hexora dan tidak memasang Python secara otomatis. Hexora dijalankan "
                        + "melalui Termux setelah langkah-langkah di bawah selesai.",
                14, WHITE, false);
        explanation.setPadding(0, dp(8), 0, 0);
        card.addView(explanation);
        content.addView(card);
        addGap(12);
    }

    private void addSection(String title, String body) {
        LinearLayout card = card();
        card.addView(text(title, 18, WHITE, true));
        TextView description = text(body, 14, MUTED, false);
        description.setPadding(0, dp(7), 0, 0);
        card.addView(description);
        content.addView(card);
        addGap(10);
    }

    private void addCommand(String label, String command) {
        LinearLayout card = card();
        card.addView(text(label, 14, WHITE, true));
        TextView code = text(command, 13, Color.rgb(222, 205, 255), false);
        code.setTypeface(Typeface.MONOSPACE);
        code.setTextIsSelectable(true);
        code.setPadding(dp(10), dp(10), dp(10), dp(10));
        code.setBackground(roundRect(Color.rgb(18, 12, 30), 10));
        LinearLayout.LayoutParams codeParams =
                new LinearLayout.LayoutParams(-1, -2);
        codeParams.topMargin = dp(9);
        card.addView(code, codeParams);

        Button copy = new Button(this);
        copy.setText("Salin perintah");
        copy.setTextColor(Color.WHITE);
        copy.setAllCaps(false);
        copy.setBackground(roundRect(PURPLE, 10));
        copy.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View view) {
                ClipboardManager clipboard =
                        (ClipboardManager) getSystemService(CLIPBOARD_SERVICE);
                if (clipboard == null) {
                    Toast.makeText(MainActivity.this,
                            "Clipboard tidak tersedia", Toast.LENGTH_SHORT).show();
                    return;
                }
                clipboard.setPrimaryClip(ClipData.newPlainText(label, command));
                Toast.makeText(MainActivity.this,
                        "Perintah disalin. Tempel di Termux.", Toast.LENGTH_SHORT).show();
            }
        });
        LinearLayout.LayoutParams buttonParams =
                new LinearLayout.LayoutParams(-1, -2);
        buttonParams.topMargin = dp(8);
        card.addView(copy, buttonParams);
        content.addView(card);
        addGap(10);
    }

    private void addTroubleshooting() {
        LinearLayout card = card();
        card.addView(text("Kalau ada kendala", 18, WHITE, true));
        String[] tips = {
                "Perintah pkg gagal: cek koneksi internet, lalu ulangi pkg update.",
                "Folder sudah ada: masuk ke folder dengan cd hexora-ai-assistant, jangan clone ulang.",
                "hexora tidak ditemukan: aktifkan environment dengan . .venv/bin/activate.",
                "Gagal mengunduh build tools pip: pastikan koneksi internet aktif saat instalasi awal.",
                "Termux tidak tersedia: pasang dari F-Droid atau GitHub resmi Termux."
        };
        for (String tip : tips) {
            TextView item = text("• " + tip, 14, MUTED, false);
            item.setPadding(0, dp(8), 0, 0);
            card.addView(item);
        }
        content.addView(card);
        addGap(10);
    }

    private void addFooter() {
        LinearLayout card = card();
        card.addView(text("Privasi dan sumber", 18, WHITE, true));
        TextView body = text(
                "Hexora adalah asisten lokal berbasis aturan, bukan model AI cloud. "
                        + "Jangan bagikan data pribadi di terminal bersama. Source code dan "
                        + "rilis tersedia di:\n" + REPOSITORY
                        + "\n\nTutorial ini tidak meminta izin internet atau akses khusus.",
                13, MUTED, false);
        body.setPadding(0, dp(8), 0, 0);
        card.addView(body);
        content.addView(card);
        TextView end = text("Dibuat dengan 💜 di Indonesia · Hexora v1.0.0",
                12, PURPLE, true);
        end.setGravity(Gravity.CENTER);
        end.setPadding(0, dp(20), 0, 0);
        content.addView(end);
    }

    private LinearLayout card() {
        LinearLayout layout = new LinearLayout(this);
        layout.setOrientation(LinearLayout.VERTICAL);
        layout.setPadding(dp(16), dp(15), dp(16), dp(15));
        layout.setBackground(roundRect(CARD, 16));
        return layout;
    }

    private TextView text(String value, int size, int color, boolean bold) {
        TextView view = new TextView(this);
        view.setText(value);
        view.setTextSize(size);
        view.setTextColor(color);
        if (bold) {
            view.setTypeface(Typeface.DEFAULT, Typeface.BOLD);
        }
        view.setLineSpacing(dp(2), 1.05f);
        return view;
    }

    private GradientDrawable roundRect(int color, int radiusDp) {
        GradientDrawable drawable = new GradientDrawable();
        drawable.setColor(color);
        drawable.setCornerRadius(dp(radiusDp));
        return drawable;
    }

    private void addGap(int heightDp) {
        View spacer = new View(this);
        content.addView(spacer, new LinearLayout.LayoutParams(1, dp(heightDp)));
    }

    private int dp(int value) {
        return (int) (value * getResources().getDisplayMetrics().density + 0.5f);
    }
}
