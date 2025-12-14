# --- CONFIGURATION ---

PAGE_SIZE = 1024        # 1 KB

LOGICAL_PAGES = 8       # Total pages in virtual memory

PHYSICAL_FRAMES = 4     # Total frames in physical RAM

MAX_INPUTS = 10         # As required by the mini project



# --- GLOBAL DATA STRUCTURES ---

# Page Table: Index = Page Number, Value = Frame Number (-1 if empty)

page_table = [-1] * LOGICAL_PAGES



# Counter to track the next available physical frame (0 to 3)

current_free_frame = 0



def print_separator():

    print("-" * 85)



def print_header():

    print_separator()

    print(f"{'Logical Addr':<15} {'Page #':<10} {'Offset':<10} "

          f"{'Frame #':<10} {'Phys Addr':<15} {'Status':<10}")

    print_separator()



def translate_address(logical_addr):

    """

    Translates logical address → physical address

    Handles page faults and loads pages if necessary.

    """

    global current_free_frame

    

    # 1. Calculate Page Number and Offset

    page_number = logical_addr // PAGE_SIZE

    offset = logical_addr % PAGE_SIZE

    

    # Validation: Check if logical address points to a valid page

    if page_number >= LOGICAL_PAGES:

        print(f"{logical_addr:<15} {'N/A':<10} {'N/A':<10} "

              f"{'N/A':<10} {'N/A':<15} {'INVALID'}")

        return



    frame_number = -1

    status = ""



    # 2. Check Page Table (hit or page fault)

    if page_table[page_number] != -1:

        frame_number = page_table[page_number]

        status = "HIT"

    else:

        # PAGE FAULT

        if current_free_frame < PHYSICAL_FRAMES:

            frame_number = current_free_frame

            page_table[page_number] = frame_number

            current_free_frame += 1

            status = "PAGE FAULT"

        else:

            # Memory full → no replacement allowed

            status = "MEM FULL"

            print(f"{logical_addr:<15} {page_number:<10} {offset:<10} "

                  f"{'N/A':<10} {'N/A':<15} {status:<10}")

            return



    # 3. Calculate Physical Address

    physical_addr = (frame_number * PAGE_SIZE) + offset



    # 4. Display Output Row

    print(f"{logical_addr:<15} {page_number:<10} {offset:<10} "

          f"{frame_number:<10} {physical_addr:<15} {status:<10}")



def main():

    print("\n=== VIRTUAL MEMORY SIMULATION ===")

    print(f"Config: {LOGICAL_PAGES} Pages | {PHYSICAL_FRAMES} Frames | {PAGE_SIZE} Bytes per Page")

    print("Enter up to 10 logical addresses. Type -1 to stop early.\n")

    

    print_header()

    

    count = 0

    while count < MAX_INPUTS:

        try:



            user_input = int(input(">> Enter Logical Address: "))



            if user_input == -1:

                print("\nExiting simulation...")

                break



            if user_input < 0:

                print("Please enter a positive address.")

                continue



            translate_address(user_input)

            count += 1  # count only valid inputs



        except ValueError:

            print("Invalid input. Please enter an integer.")



    if count >= MAX_INPUTS:

        print("\nYou have reached the maximum of 10 addresses. Simulation ended.")



if __name__ == "__main__":

    main()
