import pandas as pd

def process_excel(file_path: str) -> str:
    try:
        # Read the excel file
        # We read all sheets to ensure we get all data
        xls = pd.ExcelFile(file_path)
        
        full_text_representation = []
        
        for sheet_name in xls.sheet_names:
            df = pd.read_excel(xls, sheet_name=sheet_name)
            
            # Handle empty sheets
            if df.empty:
                continue
                
            # Convert to CSV string for compactness
            csv_string = df.to_csv(index=False)
            
            full_text_representation.append(f"--- Sheet: {sheet_name} ---\n{csv_string}")
            
        return "\n\n".join(full_text_representation)
        
    except Exception as e:
        raise Exception(f"Error processing Excel file: {str(e)}")
