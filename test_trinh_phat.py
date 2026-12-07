from trinh_phat import Player

def tao_player():
    player = Player()
    for code in ["ZM001", "ZM002", "ZM003"]:
        player.add_last(code)
    return player

def test_kich_ban_trong_de_bai():
    player = tao_player()

    assert player.play_first() == "Đang phát: ZM001"
    assert player.next_song() == "Đang phát: ZM002"
    assert player.prev_song() == "Đang phát: ZM001"
    assert player.prev_song() == "Đã ở bài đầu, không thể lùi."
    assert player.next_song() == "Đang phát: ZM002"
    assert player.next_song() == "Đang phát: ZM003"
    assert player.next_song() == "Đã ở bài cuối, không thể chuyển tiếp."
    assert player.next_song() == "Đã ở bài cuối, không thể chuyển tiếp."
    assert player.current.value == "ZM003"

def test_chua_phat_bai_nao():
    player = Player()

    assert player.current is None
    assert player.next_song() == "Chưa phát bài nào."
    assert player.prev_song() == "Chưa phát bài nào."
    assert player.current is None

def test_danh_sach_rong():
    player = Player()

    assert player.play_first() == "Danh sách phát đang trống."
    assert player.current is None

def test_lien_ket_hai_chieu():
    player = tao_player()
    first = player.head
    second = first.next
    third = second.next
    assert first.prev is None
    assert first.next is second
    assert second.prev is first
    assert second.next is third
    assert third.prev is second
    assert third.next is None
    assert player.tail is third

def test_current_giu_nguyen_tai_hai_dau():
    player = tao_player()
    player.play_first()
    first = player.current

    assert player.prev_song() == "Đã ở bài đầu, không thể lùi."
    assert player.current is first

    player.current = player.tail
    last = player.current

    assert player.next_song() == "Đã ở bài cuối, không thể chuyển tiếp."
    assert player.current is last
