# The request is to have 1 submission request sheet containing multiple requests and split that into individual requests
import argparse
import pandas as pd
from crdclib import crdclib

def readXL(xlfile, sheetlist):
    return_df = {}
    for sheet in sheetlist:
        temp_df = pd.read_excel(xlfile, sheet_name=sheet)
        return_df[sheet] = temp_df
    return return_df

def writeSubmissionXL(sheet_df, filename ):

    with pd.ExcelWriter(filename) as writer:
        for sheet, df in sheet_df.items():
            df.to_excel(writer, sheet_name=sheet, index=False)
        
    #writer.close()


def main(args):
    if args.verbose >= 1:
        print("Reading config file")
    configs = crdclib.readYAML(args.configfile)

    excel_df = readXL(configs['inputfile'], configs['pages'])
    for tab in configs['pages']:
        print(f"Tab name:\t{tab}\tDataFrame:\n{excel_df[tab]}")

    outfile = f"{configs['outputdir']}Test_output.xlsx"

    if args.verbose >=1:
        print(f"Writing workbook {outfile}")
    writeSubmissionXL(excel_df, outfile)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("-c", "--configfile", required=True,  help="Configuration file containing all the input info")
    parser.add_argument('-v', '--verbose', action='count', default=0, help=("Verbosity: -v main section -vv subroutine messages -vvv data returned shown"))

    args = parser.parse_args()

    main(args)