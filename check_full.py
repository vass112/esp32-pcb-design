with open('C:/Users/DELL/my-board/my-board.kicad_sch', 'rb') as f:
    content = f.read().decode('utf-8')

# Print everything from 'symbol' instances to 'sheet_instances'
start = content.index('\t(symbol\r\n\t\t(lib_id "Device:R"')
end = content.index('(sheet_instances')
print(content[start:end])
