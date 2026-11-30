

def test_kolom_discount_imbex_dikenali_sebagai_potongan():
    """'DISCOUNT IMBEX +5%' (PO 26 Nov - BSA) harus jadi kandidat Aturan 2,
    bukan 'LAIN' yang diabaikan diam-diam. Dipastikan Yosua 30 Nov 2026."""
    from hp_dokumen.tata_letak import _jenis_nett, _tarif_dari_judul
    assert _jenis_nett("DISCOUNT \nIMBEX +5%") == "IMBEX"
    assert abs(_tarif_dari_judul("DISCOUNT \nIMBEX +5%") - 0.05) < 1e-9
