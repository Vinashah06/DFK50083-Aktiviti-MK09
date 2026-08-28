
import streamlit as st


# ==========================================
# TAJUK APLIKASI
# ==========================================

st.title("Kalkulator BMI Klinik")

st.write("Sila masukkan berat dan tinggi pesakit.")


# ==========================================
# INPUT PENGGUNA
# ==========================================

berat_input = st.text_input("Berat (kg)", placeholder="Contoh: 60")

tinggi_input = st.text_input("Tinggi (meter)", placeholder="Contoh: 1.65")


# ==========================================
# BUTANG KIRA BMI
# ==========================================

if st.button("Kira BMI"):

    try:
        # Tukarkan input kepada nombor
        berat = float(berat_input)
        tinggi = float(tinggi_input)

        # Pengiraan BMI
        bmi = berat / (tinggi * tinggi)

    except ValueError:
        # Ralat jika pengguna memasukkan huruf
        st.error("Ralat: Sila masukkan nombor yang sah untuk berat dan tinggi.")

    except ZeroDivisionError:
        # Ralat jika tinggi ialah 0
        st.error("Ralat: Tinggi tidak boleh bernilai 0.")

    except Exception:
        # Ralat lain yang tidak dijangka
        st.error("Ralat tidak dijangka berlaku. Sila cuba lagi.")

    else:
        # Dilaksanakan jika tiada ralat berlaku
        st.success(f"BMI pesakit ialah: {bmi:.2f}")

    finally:
        # Sentiasa dilaksanakan sama ada berjaya atau gagal
        st.info("Sistem selesai memproses permintaan anda.")


# ==========================================
# PAPAR REKOD LAMA
# ==========================================

st.subheader("Rekod Pesakit Lama")

if st.button("Papar Rekod Lama"):

    try:
        # Cuba buka fail rekod pesakit
        with open("rekod_pesakit.txt", "r") as fail:

            rekod = fail.read()

        st.text_area("Rekod Lama", rekod, height=200)

    except FileNotFoundError:
        # Ralat jika fail tidak wujud
        st.warning("Fail rekod belum diwujudkan.")
