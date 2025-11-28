import streamlit as st
import pandas as pd

# --- 1. CONFIGURATION (Page Setup) ---
st.set_page_config(page_title="Al-Madina Dairy shop", page_icon="🥛", layout="wide")


if 'inventory' not in st.session_state:
    st.session_state.inventory = {
        "Fresh Milk (1L)": 220,
        "Yogurt (1kg)": 240,
        "Desi Ghee (1kg)": 1500,
        "Bread (Large)": 150,
        "Eggs (Dozen)": 300
    }

#  (Customer ka Bill)
if 'cart' not in st.session_state:
    st.session_state.cart = []

# --- 3. MAIN UI & TABS ---
st.title("🥛 Al-Madina Dairy Shop")
st.markdown("---")

# App ko 2 hisson mein divide kiya
tab1, tab2 = st.tabs(["🛒 Bill Banayein", "⚙️ Owner"])

# ===================================================
# TAB 1: SHOPKEEPER AREA (BILLING LOGIC)
# ===================================================
with tab1:
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.header("📋 Rate List (Menu)")
        
        # Current Inventory (Table)
        inventory_df = pd.DataFrame(
            list(st.session_state.inventory.items()), 
            columns=["Item Name", "Price (Rs)"]
        )
        st.dataframe(inventory_df, use_container_width=True, hide_index=True)
        
        st.divider()
        
        st.subheader("📝 New Order")
        
        all_items = list(st.session_state.inventory.keys())

        if all_items:
            # 1. Item Select karo (Dynamic List se)
            item_selected = st.selectbox("Select Item:", all_items)
            
            # 2. Price automatic aa jayegi dictionary se
            price = st.session_state.inventory.get(item_selected, 0)
            st.info(f"Rate: Rs {price}")
            
            # 3. Quantity poocho
            quantity = st.number_input("Quantity:", min_value=1, value=1)
            
            if st.button("➕ Add to Bill", type="primary"):
                total_cost = price * quantity
                
                # Cart mein dictionary append karo
                st.session_state.cart.append({
                    "Item": item_selected,
                    "Price": price,
                    "Qty": quantity,
                    "Total": total_cost
                })
                st.success(f"{item_selected} (x{quantity}) added!")
        else:
            st.error("Dukaan khali hai! Admin tab mein ja kar items dalein.")


    with col2:
        st.header("🧾 Customer Bill")
        
        if len(st.session_state.cart) > 0:
            # List of Dictionaries ko Table (DataFrame) mein convert karo
            df = pd.DataFrame(st.session_state.cart)
            st.dataframe(df, use_container_width=True, hide_index=True)
            
            # Grand Total Calculation
            grand_total = df["Total"].sum()
            
            st.divider()
            st.markdown(f"<h2 style='text-align: right; color: green;'>💰 Grand Total: Rs {grand_total}</h2>", unsafe_allow_html=True)
            
            # Clear Bill Button
            if st.button("🗑️ Clear / New Order"):
                st.session_state.cart = []
                st.rerun() # Page ko refresh karo
        else:
            st.info("Abhi tak koi item add nahi kiya gaya.")


# ===================================================
# TAB 2: OWNER AREA (INVENTORY MANAGEMENT)
# ===================================================
with tab2:
    st.header("⚙️ Inventory Manager")
    st.write("Yahan aap naye items add kar sakte hain ya purane ki qeemat badal sakte hain.")
    
    col_a, col_b = st.columns(2)
    
    with col_a:
        st.subheader("➕ Add / Update Item")
        with st.form("inventory_form"):
            new_name = st.text_input("Item Name (e.g. Lassi)")
            new_price = st.number_input("Price (Rs)", min_value=1, value=100)
            
            submit = st.form_submit_button("Save / Update Price", type="primary")
            
            if submit:
                if new_name:
                    # DICTIONARY UPDATE LOGIC (Key-Value)
                    st.session_state.inventory[new_name] = new_price
                    st.success(f"'{new_name}' saved @ Rs {new_price}. (Price updated if item existed)")
                    st.rerun() 
                else:
                    st.warning("Item ka naam likhna zaroori hai!")
    
    with col_b:
        st.subheader("📦 Current Stock List")
        if st.session_state.inventory:
            # Dynamic Inventory Table dikhana
            inventory_data = pd.DataFrame(
                list(st.session_state.inventory.items()), 
                columns=["Item Name", "Price (Rs)"]
            )
            st.dataframe(inventory_data, use_container_width=True, hide_index=True)
        else:
            st.text("No items in stock.")

# --- FOOTER ---
st.caption("Developed by Aamna")