import streamlit as st
import re
import html

st.title("Regex Data Validator & Entity Sanitizer")

cid = st.text_input("Customer ID:", "C101")
pincode = st.text_input("Pincode:", "201310")
raw_name = st.text_input(
    "Full Name:", "Asha Sharma <User>"
)

if st.button("Validate & Sanitize Input"):

    cid_valid = bool(
        re.fullmatch(r'C[0-9]{3}', cid.strip().upper())
    )

    pin_valid = bool(
        re.fullmatch(r'[0-9]{6}', pincode.strip())
    )

    clean_name = html.escape(raw_name.strip())

    if cid_valid and pin_valid:
        st.success("Valid Input!")
        st.write("Customer ID:", cid)
        st.write("Pincode:", pincode)
        st.write("Sanitized Name:", clean_name)
    else:
        st.error(
            f"Validation Failure! CID Valid: {cid_valid} | "
            f"Pincode Valid: {pin_valid}"
        )
