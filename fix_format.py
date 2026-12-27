with open('index.html','r',encoding='utf-8') as f:
    lines = f.readlines()
# Delete lines 186-203 inclusive (1-indexed) -> indices 185..202
del lines[185:203]
# New block to insert
new_block = [
    '  case "FORMAT":\n',
    '   {\n',
    '    let drive=cwd[0]; if(a[1]) drive=a[1].toUpperCase();\n',
    '    if(!FS[drive]){ writeln("Drive not found"); break; }\n',
    '    writeln(`Insert new diskette in drive ${drive} and press ENTER`);\n',
    '    HALTED=true;\n',
    '    FORMAT_WAITING = true;\n',
    '    FORMAT_DRIVE = drive;\n',
    '   }\n',
    '   break;\n'
]
lines[185:185] = new_block
with open('index.html','w',encoding='utf-8') as f:
    f.writelines(lines)
print('Done')