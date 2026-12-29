# secondtake-lab

Kiểm chứng số học chính xác (Fraction) các con số trong abstract của
**Secondtake** — *Secondtake: 20-fold compression of calcium and voltage
imaging, judged against a second recording of the same activity*
(Saifelden Mohamed Ismail, arXiv:2612.45252, nộp 28/12/2026). Chỉ đọc
abstract chính thức trên arXiv; repo này **không** tái lập codec, Suite2p,
CaImAn hay bản ghi mô phỏng lần hai của bài báo. Mọi mô hình đồ chơi đều
ghi rõ là đồ chơi.

## Bối cảnh từ abstract

- Benchmark 48 bản ghi công khai từ 12 lab; quy tắc công bằng: bản giải mã
  được chấp nhận khi Suite2p và CaImAn thấy nó không xa bản gốc hơn một
  bản ghi thứ hai mô phỏng của cùng hoạt động.
- Kho lossy giữ mọi pixel với bước lượng tử thô đạt **cả 10 điều kiện**
  trên 40 bản ghi held-out ở mức nhỏ hơn raw **20 lần**.
- Codec Anscombe đang dùng trong ngành đạt chín điều kiện phân tích ở
  **4,5 lần**; codec video x265 trượt **5 trong 10** điều kiện ở 20 lần.
- Kho chỉ giữ tế bào và vẽ lại nhiễu nhỏ hơn **75 lần** nhưng trượt điều
  kiện CaImAn tìm lại tế bào.
- Codec lossless của tác giả khớp kích thước JPEG XL (tốt nhất trong 8
  bộ nén) và ghi nhanh hơn cài đặt nhanh nhất của JPEG XL.
- Kết quả đúng cho bản ghi **trung vị**, không phải từng bản ghi; đa số
  bản ghi held-out chứa ít tế bào.

Abstract không nêu: định nghĩa 10 điều kiện, bước lượng tử, kích thước/tốc
độ tuyệt đối của codec lossless, dung sai "khớp kích thước", kết quả từng
bản ghi, hay phân phối số tế bào.

## Phát hiện chính

1. **Cùng tỉ lệ 20x, hai phán quyết trái ngược**: kho bước thô 10/10 điều
   kiện, x265 chỉ 5/10 — chênh đúng 5 điều kiện ở cùng kích thước
   (1/20 = 5% raw, 50 GB/TB). Tỉ lệ nén một mình không nói gì về độ an
   toàn phân tích; cách phân bổ sai số mới quyết định.
2. **Kho bước thô nhỏ hơn Anscombe 40/9 ≈ 4,444 lần** (5% so với 2/9 ≈
   22,22% raw; 50 so với 222,2 GB/TB) mà vẫn đạt thêm ít nhất một điều
   kiện: Anscombe được abstract ghi đạt "chín điều kiện phân tích" —
   trạng thái điều kiện thứ mười không nêu, nên số điều kiện đạt của
   Anscombe chỉ xác định trong khoảng 9..10, còn kho chỉ-giữ-tế-bào là
   0..9 (chỉ biết trượt ít nhất một).
3. **75x của kho chỉ-giữ-tế-bào** = 1/75 ≈ 1,33% raw (13,3 GB/TB), nhỏ
   hơn kho bước thô 15/4 = 3,75 lần và Anscombe 50/3 ≈ 16,67 lần, nhưng
   trượt đúng điều kiện cốt lõi (CaImAn tìm lại tế bào) — phần tiết kiệm
   thêm 3,75x mua bằng việc mất tế bào mà pipeline thứ hai cần.
4. **Held-out 40/48 = 5/6 ≈ 83,33%**, còn 8 bản ghi ngoài held-out; trung
   bình đúng 4 bản ghi/lab. "Đa số held-out ít tế bào" nghĩa là 21..40
   bản ghi ít tế bào, tối đa 19 bản ghi dày tế bào — chế độ khó nhất
   (nhiều tế bào chồng lấn) là thiểu số trong chính tập kiểm chứng.
5. **Caveat trung vị rất mạnh (cận đồ chơi)**: nếu mỗi điều kiện chỉ cần
   bản ghi trung vị đạt, mỗi điều kiện có thể trượt tới 20/40 bản ghi;
   xếp các lần trượt phủ kín thì số bản ghi đạt **cả 10 điều kiện** có
   thể thấp tới 0/40 mà vẫn khớp abstract. "Đúng cho trung vị" không
   chứng nhận bất kỳ bản ghi cụ thể nào.
6. **Ngưỡng là một bản ghi mô phỏng ngẫu nhiên (đồ chơi)**: kho nằm đúng
   tại sàn nhiễu của bản ghi thứ hai đạt mỗi điều kiện với xác suất ~1/2;
   10 điều kiện độc lập cho 1/1024 ≈ 0,10% đạt cả mười. Điều kiện thật
   có tương quan nên đây chỉ là minh họa sàn — nhưng nó cho thấy phán
   quyết gần biên phụ thuộc hạt giống mô phỏng mà abstract không nêu.
7. **Đồ chơi tốc độ/lượng tử**: raw 16-bit thì 20x ≈ 0,8 bit/pixel,
   4,5x ≈ 3,556 bit/pixel, 75x ≈ 0,213 bit/pixel; khoảng cách tốc độ
   bước thô–Anscombe ≈ log2(40/9) ≈ 2,152 bit/mẫu. MSE lượng tử đều là
   step²/12 — nhân đôi bước gấp bốn MSE. Nếu chỉ giữ pixel tế bào và vẽ
   lại nhiễu miễn phí, 75x hàm ý pixel tế bào ≤ 1/75 tổng pixel trước
   khi nén tiếp.
8. **Tuyên bố lossless không có con số**: "khớp kích thước JPEG XL, ghi
   nhanh hơn cài đặt nhanh nhất" chỉ cho tỉ lệ kích thước ≈1 (dung sai
   không nêu) và tỉ lệ tốc độ >1 (giá trị không nêu) trên 8 bộ nén —
   không kiểm chứng được từ abstract.

## Chạy

```bash
python3 -m unittest discover -s tests -v   # 17 test
python3 benchmarks/run_benchmarks.py       # 7 bảng census
```

Thư viện chuẩn thuần Python, không phụ thuộc ngoài.

## English summary

Exact-arithmetic (Fraction) census of the abstract of *Secondtake*
(arXiv:2612.45252): a coarse-step lossy store passes all 10 Suite2p/CaImAn
conditions at 20x on 40 held-out recordings, Anscombe reaches nine analysis
conditions at 4.5x, x265 fails 5 of 10 at the same 20x, and a cells-only
75x store fails CaImAn re-detection. Key findings: identical 20x ratios
with opposite verdicts; the coarse store is 40/9x smaller than Anscombe;
"holds for the median recording" is consistent with as few as 0/40
recordings passing all ten conditions jointly; most held-out recordings
hold few cells (dense ones are at most 19/40); the lossless-vs-JPEG-XL
claim carries no numbers. Abstract only — no reimplementation; toy models
are labelled as toys.
