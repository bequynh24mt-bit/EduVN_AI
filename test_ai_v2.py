from ai_hoc_tap_toi_uu_gpu import CauHinhThietBi, TriThucPhoQuat, XuLyDuLieu, BoNaoSieuViet, HuanLuyenVien
import torch

def test_ai():
    print("--- BẮT ĐẦU TEST NHANH ---")
    
    # 1. Setup
    config = CauHinhThietBi()
    data_source = TriThucPhoQuat()
    text = data_source.lay_du_lieu()
    
    # 2. Xử lý
    processor = XuLyDuLieu(text)
    
    # 3. Model nhỏ để test nhanh
    brain = BoNaoSieuViet(processor.vocab_size, embedding_dim=32, hidden_dim=64, n_layers=1)
    
    # 4. Train cực ngắn (1 epoch)
    trainer = HuanLuyenVien(brain, processor, config.device)
    print("Test training 1 epoch...")
    trainer.train(epochs=1)
    
    # 5. Test logic trả lời
    questions = ["Newton là ai?", "Hố đen là gì?", "Python"]
    print("\n--- KIỂM TRA TRÍ TUỆ (LOGIC TRA CỨU) ---")
    
    for q in questions:
        print(f"Hỏi: {q}")
        # Test logic tìm context
        kw = q.replace("là gì", "").replace("ai là", "").replace("?", "").strip()
        context = trainer.tim_kiem_context(kw)
        print(f"  -> Context tìm thấy: {context[:50]}..." if context else "  -> Không tìm thấy context")
        
        # Test trả lời giả định
        ans = trainer.tra_loi(q)
        print(f"  -> AI Trả lời (demo): {ans[:50]}...")
        print("-" * 20)
        
if __name__ == "__main__":
    test_ai()
