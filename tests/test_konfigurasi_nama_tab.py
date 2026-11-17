"""Nama tab PO harus terbaca walau 'PO' menempel ke angka tanggal."""
from hp_dokumen.konfigurasi import pecah_nama_tab


def test_po_tanpa_spasi_sebelum_tanggal_tetap_terbaca():
    # 'PO13 Nov - Luwes (Kestalan)', November 2026: tanpa ini tanggal
    # dokumen jatuh ke hari dicetak, bukan 13 November.
    assert pecah_nama_tab("PO13 Nov - Luwes (Kestalan)") == ((13, 11, None), "Luwes (Kestalan)")


def test_kata_berawalan_po_bukan_dianggap_po():
    # Nama customer seperti 'POLO Kids' tidak boleh terpotong jadi 'LO Kids'.
    assert pecah_nama_tab("POLO Kids") == (None, "POLO Kids")
