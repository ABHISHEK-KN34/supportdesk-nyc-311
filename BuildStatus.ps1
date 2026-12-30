$ErrorActionPreference='Stop'
$excel=New-Object -ComObject Excel.Application
$excel.Visible=$false
$excel.DisplayAlerts=$false
try {
 $book=$excel.Workbooks.Add(-4167)
 $raw=$book.Worksheets.Item(1)
 $raw.Name='Requests'
 $sheet=$book.Worksheets.Add()
 $sheet.Name='Status'
 $inputRows=Import-Csv -LiteralPath (Join-Path $PSScriptRoot 'requests.csv')
 $n=$inputRows.Count+1
 $values=[object[,]]::new($n,2)
 $values[0,0]='unique_key'
 $values[0,1]='status'
 for($i=1;$i -lt $n;$i++){
  $values[$i,0]=$inputRows[$i-1].unique_key
  $values[$i,1]=$inputRows[$i-1].status
 }
 $raw.Range("A1:B$n").Value2=$values
 $raw.Columns('A:B').ColumnWidth=23
 $raw.Range('A1:B1').Font.Bold=$true
 $sheet.Columns('A:B').ColumnWidth=27
 $sheet.Range('A1:B1').Merge()
 $sheet.Range('A1').Value2='NYC 311   /   Request status'
 $sheet.Range('A1').Font.Size=17
 $sheet.Range('A1').Font.Bold=$true
 $sheet.Range('A1').Font.Color=0x49321b
 $sheet.Rows(1).RowHeight=40
 $sheet.Range('A2:B2').Merge()
 $sheet.Range('A2').Value2='DSNY    |    3-9 February 2025    |    NYC Open Data'
 $cache=$book.PivotCaches().Create(1,"Requests!R1C1:R${n}C2")
 $pivot=$cache.CreatePivotTable($sheet.Range('A4'),'StatusCounts')
 $pivot.PivotFields('status').Orientation=1
 $field=$pivot.AddDataField($pivot.PivotFields('unique_key'),'Requests received',-4112)
 $field.NumberFormat='#,##0'
 $pivot.TableStyle2='PivotStyleMedium9'
 $sheet.Range('A10:B10').Merge()
 $sheet.Range('A10').Value2='Only closed cases have measured durations here.'
 $sheet.Range('A11:B11').Merge()
 $sheet.Range('A11').Value2='Source: requests.csv | ID and status only'
 $sheet.Columns('A:B').ColumnWidth=28
 $book.RemovePersonalInformation=$true
 $book.SaveAs((Join-Path $PSScriptRoot 'Status.xlsx'),51)
 $sheet.Range('B8').Text
}finally{
 if($book){$book.Close($false)}
 $excel.Quit()
 [void][System.Runtime.InteropServices.Marshal]::FinalReleaseComObject($excel)
}
