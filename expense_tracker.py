import pandas as pd
import streamlit as st
import sqlite3 as sql

# Database Connection
conn = sql.connect("expense.db", check_same_thread=False)
c = conn.cursor()

# Create Table
c.execute('''
    CREATE TABLE IF NOT EXISTS expense(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        category TEXT,
        amount INTEGER,
        date TEXT)
''')
conn.commit()


# Add Expense
def add_expense(category, amount, date):
    c.execute(
        '''INSERT INTO expense(category, amount, date) VALUES(?,?,?)''',
        (category, amount, str(date))
    )
    conn.commit()


# View Expenses
def view_expense():
    c.execute('''SELECT * FROM expense''')
    data = c.fetchall()
    df = pd.DataFrame(data, columns=['ID', 'Category', 'Amount Rs', 'Date'])
    return df


# Delete Expense
def delete_expense(id):
    c.execute('''DELETE FROM expense WHERE id = ?''', (id,))
    conn.commit()


# Update Expense
def update_expense(id, category, amount, date):
    c.execute(
        '''UPDATE expense
           SET category = ?, amount = ?, date = ?
           WHERE id = ?''',
        (category, amount, str(date), id)
    )
    conn.commit()


# Streamlit App
def expense_app():

    st.set_page_config(page_title="Expense Manager App")
    st.title("💰 Expense Manager App")

    choice = st.sidebar.selectbox(
        '📋Options',
        ['➕ New Expense','📊 View all Expenses','✏️ Update Expenses','🗑️ Delete Expenses']
    )

    # Add New Expense
    if choice == '➕ New Expense':

        st.subheader("➕ Enter Your Expense")

        category = st.text_input("Enter Expense Category")
        amt = st.number_input(
            'Enter Amount Rs.',
            min_value=0.0,
            step=1.0
        )
        date = st.date_input('Enter Date')

        if st.button('Save Expense'):

            if category.strip() == "":
                st.warning("Please enter a category.")
            else:
                add_expense(category, int(amt), date)
                st.success("Expense Added Successfully")
                st.dataframe(view_expense())

    # View Expenses
    elif choice == '📊 View all Expenses':

        st.subheader("📊 All Expense Detailss")

        df = view_expense()

        if df.empty:
            st.info("No expenses found.")
        else:
            st.dataframe(df)

    # Update Expense
    elif choice == '✏️ Update Expenses':

        st.subheader('✏️ Update Expense')

        df = view_expense()

        if df.empty:
            st.info("No expenses available to update.")
        else:
            st.dataframe(df)

            selected_id = st.number_input(
                'Select ID to Update',
                min_value=1,
                step=1
            )

            category_upd = st.text_input(
                'Enter Updated Expense Category'
            )

            amt_upd = st.number_input(
                'Enter Updated Amount',
                min_value=0.0,
                step=1.0
            )

            date_upd = st.date_input(
                'Enter Updated Date'
            )

            if st.button('Update Expense'):
                update_expense(
                    int(selected_id),
                    category_upd,
                    int(amt_upd),
                    date_upd
                )
                st.success("Expense Updated Successfully")
                st.dataframe(view_expense())

    # Delete Expense
    elif choice == '🗑️ Delete Expenses':

        st.subheader('🗑️ Delete Expense')

        df = view_expense()

        if df.empty:
            st.info("No expenses available to delete.")
        else:
            st.dataframe(df)

            id_to_delete = st.number_input(
                'Select ID to Delete',
                min_value=1,
                step=1
            )

            if st.button('Delete Expense'):
                delete_expense(int(id_to_delete))
                st.success('Expense Deleted Successfully')
                st.dataframe(view_expense())


expense_app()