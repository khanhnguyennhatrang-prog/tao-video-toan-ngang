Chào các em, hôm nay chúng ta học bài hai mươi, phương trình đường thẳng, thuộc chương bảy: phương pháp tọa độ trong mặt phẳng, môn Toán mười, bộ sách Kết nối tri thức với cuộc sống. Học xong bài này, các em cần nhận biết vectơ pháp tuyến, vectơ chỉ phương; lập phương trình tổng quát, tham số; giải thích liên hệ với đồ thị hàm số bậc nhất; và vận dụng vào bài toán thực tiễn.

Hoạt động một, mở đầu: từ hình học đến đại số. Trong các phần mềm vẽ hình như GeoGebra hay AutoCAD, máy tính “hiểu” một đường thẳng bằng cách nào? Đường thẳng là một tập hợp điểm, được xác định bởi tính chất đặc trưng của các điểm thuộc đường thẳng đó. Ta “đại số hóa” đường thẳng bằng cách thể hiện tính chất đặc trưng đó bởi điều kiện đối với tọa độ của các điểm. Câu hỏi của bài học: điểm [M(x;y)|M tọa độ ích, y] thuộc đường thẳng [Δ|đen ta] khi [x|ích] và [y|y] thỏa mãn điều kiện nào?

Một, phương trình tổng quát, vectơ pháp tuyến. Hoạt động một. Cho vectơ [n ≠ 0|n khác vectơ không] và điểm [A.|A.] Tìm tập hợp những điểm [M|M] sao cho [AM|vectơ A M] vuông góc với [n.|n.] Gợi ý: quan sát hình bảy chấm một a, xét xem đường thẳng [AM|A M] có phương như thế nào so với giá của [n.|n.]

Lời giải. Đó là đường thẳng đi qua [A|A] và vuông góc với giá của [n.|vectơ n.] Định nghĩa: vectơ [n|n] khác [0|vectơ không] được gọi là vectơ pháp tuyến của đường thẳng [Δ|đen ta] nếu giá của nó vuông góc với [Δ.|đen ta.] Nhận xét: nếu [n|n] là vectơ pháp tuyến của [Δ|đen ta] thì [kn|ca n] [(k ≠ 0)|với ca khác không] cũng là vectơ pháp tuyến của [Δ.|đen ta.] Đường thẳng hoàn toàn xác định nếu biết một điểm và một vectơ pháp tuyến của nó.

Ví dụ một. Cho tam giác có ba đỉnh [A(3;1),|A tọa độ ba, một,] [B(4;0),|B tọa độ bốn, không,] [C(5;3).|C tọa độ năm, ba.] Chỉ ra một vectơ pháp tuyến của đường trung trực của đoạn thẳng [AB|A B] và một vectơ pháp tuyến của đường cao kẻ từ [A|A] của tam giác [ABC.|A B C.] Gợi ý: đường trung trực và đường cao đều vuông góc với một đoạn thẳng, hãy tìm đoạn thẳng đó trong mỗi trường hợp.

Lời giải. Đường trung trực của [AB|A B] vuông góc với [AB|A B] nên có vectơ pháp tuyến [AB(1;−1).|A B tọa độ một, trừ một.] Đường cao kẻ từ [A|A] vuông góc với [BC|B C] nên có vectơ pháp tuyến [BC(1;3).|B C tọa độ một, ba.]

Phương trình tổng quát của đường thẳng. Hoạt động hai. Đường thẳng [Δ|đen ta] đi qua [A(x₀;y₀),|A tọa độ ích không, y không,] có vectơ pháp tuyến [n(a;b).|n tọa độ a, bê.] Chứng minh [M(x;y) ∈ Δ|M tọa độ ích, y thuộc đen ta] [⇔ a(x − x₀) + b(y − y₀) = 0|khi và chỉ khi a nhân ích trừ ích không, cộng bê nhân y trừ y không, bằng không] [(1).|gọi là phương trình một.] Gợi ý: điểm [M|M] thuộc [Δ|đen ta] khi vectơ [AM|A M] vuông góc với vectơ [n,|n,] rồi viết điều đó bằng tích vô hướng.

Lời giải. Ta có [AM = (x − x₀; y − y₀).|vectơ A M bằng ích trừ ích không, y trừ y không.] [M ∈ Δ ⇔ AM ⊥ n|M thuộc đen ta khi và chỉ khi A M vuông góc với n,] [⇔ n·AM = 0|khi và chỉ khi n nhân vô hướng A M bằng không,] [⇔ a(x − x₀) + b(y − y₀) = 0.|khi và chỉ khi a nhân ích trừ ích không, cộng bê nhân y trừ y không, bằng không.] Đặt [c = −ax₀ − by₀|xê bằng trừ a ích không trừ bê y không] thì phương trình một có dạng [ax + by + c = 0.|a ích cộng bê y cộng xê bằng không.] Kết luận: trong mặt phẳng tọa độ, mọi đường thẳng đều có phương trình tổng quát dạng [ax + by + c = 0,|a ích cộng bê y cộng xê bằng không,] với [a|a] và [b|bê] không đồng thời bằng [0.|không.] Ngược lại, mỗi phương trình dạng [ax + by + c = 0|a ích cộng bê y cộng xê bằng không] với [a, b|a, bê] không đồng thời bằng [0|không] đều là phương trình của một đường thẳng, nhận [n(a;b)|n tọa độ a, bê] là một vectơ pháp tuyến.

Ví dụ hai. Lập phương trình tổng quát của đường thẳng [Δ|đen ta] đi qua điểm [A(2;1)|A tọa độ hai, một] và nhận [n(3;4)|n tọa độ ba, bốn] là một vectơ pháp tuyến. Gợi ý: thay tọa độ điểm và tọa độ vectơ pháp tuyến vào dạng phương trình vừa chứng minh.

Lời giải. [3(x − 2) + 4(y − 1) = 0|Ba nhân ích trừ hai, cộng bốn nhân y trừ một, bằng không] hay [3x + 4y − 10 = 0.|ba ích cộng bốn y trừ mười bằng không.]

Luyện tập một. Tam giác có ba đỉnh [A(−1;5),|A tọa độ trừ một, năm,] [B(2;3),|B tọa độ hai, ba,] [C(6;1).|C tọa độ sáu, một.] Lập phương trình tổng quát của đường cao kẻ từ [A|A] của tam giác [ABC.|A B C.] Gợi ý: đường cao kẻ từ [A|A] vuông góc với cạnh [BC,|B C,] từ đó chọn vectơ pháp tuyến.

Lời giải. [BC = (4;−2),|Vectơ B C bằng bốn, trừ hai,] chọn vectơ pháp tuyến [n(2;−1).|n tọa độ hai, trừ một.] Phương trình: [2(x + 1) − 1(y − 5) = 0|hai nhân ích cộng một, trừ một nhân y trừ năm, bằng không] hay [2x − y + 7 = 0.|hai ích trừ y cộng bảy bằng không.]

Ví dụ ba. Lập phương trình đường thẳng [Δ|đen ta] đi qua điểm [A(0;b)|A tọa độ không, bê] và có vectơ pháp tuyến [n(a;−1).|n tọa độ a, trừ một.] Đường thẳng [Δ|đen ta] có mối liên hệ gì với đồ thị của hàm số [y = ax + b?|y bằng a ích cộng bê?] Gợi ý: viết phương trình tổng quát, rồi thử rút [y|y] theo [x.|ích.]

Lời giải. [Δ:|Đen ta:] [a(x − 0) − 1(y − b) = 0|a nhân ích trừ không, trừ một nhân y trừ bê, bằng không] hay [ax − y + b = 0.|a ích trừ y cộng bê bằng không.] [ax − y + b = 0 ⇔ y = ax + b.|a ích trừ y cộng bê bằng không tương đương y bằng a ích cộng bê.] Vậy đồ thị của hàm số [y = ax + b|y bằng a ích cộng bê] chính là đường thẳng [Δ:|đen ta:] [ax − y + b = 0.|a ích trừ y cộng bê bằng không.]

Luyện tập hai. Chỉ ra một vectơ pháp tuyến của đường thẳng [Δ:|đen ta:] [y = 3x + 4.|y bằng ba ích cộng bốn.] Gợi ý: đưa phương trình về dạng tổng quát rồi đọc các hệ số.

Lời giải. [Δ:|Đen ta:] [3x − y + 4 = 0|ba ích trừ y cộng bốn bằng không] nên có vectơ pháp tuyến [n(3;−1).|n tọa độ ba, trừ một.] Nhận xét: cho đường thẳng [Δ:|đen ta:] [ax + by + c = 0.|a ích cộng bê y cộng xê bằng không.] Nếu [b = 0:|bê bằng không:] [Δ|đen ta] có dạng [x = m|ích bằng mờ] với [m = −c/a,|mờ bằng trừ xê phần a,] vuông góc với [Ox.|trục O ích.] Nếu [b ≠ 0:|bê khác không:] [Δ|đen ta] có dạng [y = nx + p|y bằng nờ ích cộng pê] với [n = −a/b,|nờ bằng trừ a phần bê,] [p = −c/b.|pê bằng trừ xê phần bê.]

Hai, phương trình tham số, vectơ chỉ phương. Hoạt động ba. Trong hình bảy chấm hai a, nếu một vật thể chuyển động với vectơ vận tốc bằng [v|v] và đi qua [A|A] thì nó di chuyển trên đường nào? Gợi ý: vectơ vận tốc cho biết hướng chuyển động, hãy tìm đường thẳng qua [A|A] cùng phương với nó.

Lời giải. Vật thể di chuyển trên đường thẳng [Δ₂.|đen ta hai.] Định nghĩa: vectơ [u|u] khác [0|vectơ không] được gọi là vectơ chỉ phương của đường thẳng [Δ|đen ta] nếu giá của nó song song hoặc trùng với [Δ.|đen ta.] Nhận xét: nếu [u|u] là vectơ chỉ phương thì [ku|ca u] [(k ≠ 0)|với ca khác không] cũng là vectơ chỉ phương. Nếu [n(a;b)|n tọa độ a, bê] là vectơ pháp tuyến của [Δ|đen ta] thì [u(−b;a)|u tọa độ trừ bê, a] là vectơ chỉ phương của [Δ|đen ta] và ngược lại.

Ví dụ bốn. Cho [A(3;2),|A tọa độ ba, hai,] [B(1;−4).|B tọa độ một, trừ bốn.] Chỉ ra hai vectơ chỉ phương của đường thẳng [AB.|A B.] Gợi ý: vectơ [AB|A B] là một đáp số, vectơ còn lại lấy cùng phương với nó.

Lời giải. [AB(−2;−6)|Vectơ A B tọa độ trừ hai, trừ sáu,] và [u = −1/2 AB = (1;3).|vectơ u bằng trừ một phần hai vectơ A B, bằng một, ba.]

Luyện tập ba. Chỉ ra một vectơ chỉ phương của đường thẳng [Δ:|đen ta:] [2x − y + 1 = 0.|hai ích trừ y cộng một bằng không.] Gợi ý: đọc vectơ pháp tuyến trước, rồi đổi sang vectơ chỉ phương theo nhận xét.

Lời giải. [n(2;−1)|Vectơ pháp tuyến n tọa độ hai, trừ một,] nên [u(1;2)|u tọa độ một, hai] là một vectơ chỉ phương.

Hoạt động bốn. Một vật thể khởi hành từ [A(2;1)|A tọa độ hai, một] và chuyển động thẳng đều với vectơ vận tốc [v(3;4).|v tọa độ ba, bốn.] Câu a, vật thể chuyển động trên đường thẳng nào? Câu b, chứng minh tại thời điểm [t|tê] [(t > 0),|với tê lớn hơn không,] vật thể ở vị trí có tọa độ [(2 + 3t; 1 + 4t).|hai cộng ba tê, một cộng bốn tê.] Gợi ý: sau thời gian [t,|tê,] vật đi được vectơ bằng [t|tê] lần vectơ vận tốc.

Lời giải. Câu a, đường thẳng đi qua [A(2;1),|A tọa độ hai, một,] có vectơ chỉ phương [v(3;4).|v tọa độ ba, bốn.] Câu b, tại thời điểm [t|tê] vật ở [M|M] với [AM = tv = (3t;4t),|vectơ A M bằng tê nhân vectơ v, bằng ba tê, bốn tê,] nên [M(2 + 3t; 1 + 4t).|M tọa độ hai cộng ba tê, một cộng bốn tê.]

Phương trình tham số của đường thẳng. Cho đường thẳng [Δ|đen ta] đi qua điểm [A(x₀;y₀)|A tọa độ ích không, y không] và có vectơ chỉ phương [u(a;b).|u tọa độ a, bê.] Khi đó điểm [M(x;y)|M tọa độ ích, y] thuộc [Δ|đen ta] khi và chỉ khi tồn tại số thực [t|tê] sao cho [AM = tu,|vectơ A M bằng tê nhân vectơ u,] hay [x = x₀ + at|ích bằng ích không cộng a tê] và [y = y₀ + bt.|y bằng y không cộng bê tê.] Hệ đó được gọi là phương trình tham số của đường thẳng [Δ,|đen ta,] [t|tê] là tham số.

Ví dụ năm. Lập phương trình tham số của [Δ|đen ta] đi qua [A(2;−3),|A tọa độ hai, trừ ba,] có vectơ chỉ phương [u(4;−1).|u tọa độ bốn, trừ một.] Gợi ý: thay tọa độ điểm và tọa độ vectơ chỉ phương vào hệ vừa nêu.

Lời giải. [x = 2 + 4t|Ích bằng hai cộng bốn tê] và [y = −3 − t.|y bằng trừ ba trừ tê.]

Luyện tập bốn. Lập phương trình tham số của [Δ|đen ta] đi qua [M(−1;2)|M tọa độ trừ một, hai] và song song với [d:|đê:] [3x − 4y − 1 = 0.|ba ích trừ bốn y trừ một bằng không.] Gợi ý: hai đường thẳng song song thì có cùng vectơ chỉ phương.

Lời giải. [n_d(3;−4)|Đường thẳng đê có vectơ pháp tuyến ba, trừ bốn,] nên [u(4;3)|u tọa độ bốn, ba] là vectơ chỉ phương của [Δ.|đen ta.] Phương trình tham số: [x = −1 + 4t|ích bằng trừ một cộng bốn tê] và [y = 2 + 3t.|y bằng hai cộng ba tê.]

Ví dụ sáu. Lập phương trình tham số của đường thẳng đi qua hai điểm [A(2;3)|A tọa độ hai, ba] và [B(1;5).|B tọa độ một, năm.] Gợi ý: đường thẳng đi qua hai điểm nhận vectơ nối hai điểm đó làm vectơ chỉ phương.

Lời giải. Đường thẳng [AB|A B] đi qua [A(2;3)|A tọa độ hai, ba] và có vectơ chỉ phương [AB = (−1;2).|A B bằng trừ một, hai.] Phương trình tham số: [x = 2 − t|ích bằng hai trừ tê] và [y = 3 + 2t.|y bằng ba cộng hai tê.] Phương trình tổng quát: vectơ pháp tuyến [n(2;1),|n tọa độ hai, một,] [2(x − 2) + 1(y − 3) = 0|hai nhân ích trừ hai, cộng một nhân y trừ ba, bằng không] hay [2x + y − 7 = 0.|hai ích cộng y trừ bảy bằng không.]

Luyện tập năm. Lập phương trình tham số và phương trình tổng quát của đường thẳng đi qua hai điểm phân biệt [A(x₁;y₁),|A tọa độ ích một, y một,] [B(x₂;y₂).|B tọa độ ích hai, y hai.] Gợi ý: làm như ví dụ sáu với tọa độ bằng chữ.

Lời giải. Vectơ chỉ phương [AB = (x₂ − x₁; y₂ − y₁).|A B bằng ích hai trừ ích một, y hai trừ y một.] Phương trình tham số: [x = x₁ + (x₂ − x₁)t|ích bằng ích một cộng, ích hai trừ ích một, nhân tê] và [y = y₁ + (y₂ − y₁)t.|y bằng y một cộng, y hai trừ y một, nhân tê.] Vectơ pháp tuyến [n(y₂ − y₁; x₁ − x₂).|n tọa độ y hai trừ y một, ích một trừ ích hai.] Phương trình tổng quát: [(y₂ − y₁)(x − x₁) − (x₂ − x₁)(y − y₁) = 0.|y hai trừ y một, nhân ích trừ ích một, trừ, ích hai trừ ích một, nhân y trừ y một, bằng không.] Hẹn gặp lại các em ở phần hai: vận dụng và luyện tập.
