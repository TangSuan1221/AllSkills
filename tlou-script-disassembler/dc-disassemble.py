import struct
import sys
import re
import os

#
## StringId Generation
#

def create_table(poly):
  init=0
  l=[0]*256
  for i in range(256):
    t=init^(i<<24)
    for j in range(8):
      mask=1<<31
      if(mask&t!=0):
          t=(t<<1)^poly
      else:
          t=(t<<1)
    l[i]=t&0xffffffff
  return l

crc32_table = create_table(0x04c11db7)

def crc32(s, init=0):
  crc = init
  if s:
    for c in s:
      crc = (crc32_table[ ((crc>>24) ^ ord(c)) & 0xff ] \
        ^ (crc << 8)) & 0xffffffff
  return crc

def fnv1a_64(s):
  fnv = 0xcbf29ce484222325
  for c in s:
    fnv = ((ord(c) ^ fnv) * 0x100000001b3) \
       & 0xffffffffffffffff
  return fnv
  
def StringId(s):
  return crc32(s)

vector_id = StringId('vector')                 # 0x012f77fe
string_id = StringId('string')                 # 0x0b3952e7
float_id = StringId('float')                   # 0x0f182ec3
angle_id = StringId('angle')                   # 0x13812cd6
state_id = StringId('state')                   # 0x2e6743e3
direction_id = StringId('direction')           # 0x7194cbe7
color_id = StringId('color')                   # 0x71e73c6c
boolean_id = StringId('boolean')               # 0x8b4e76ff
vec4_id = StringId('vec4')                     # 0x93bd2e95
script_lambda_id = StringId('script-lambda')   # 0x9ed499e1
function_id = StringId('function')             # 0xab3eb31f
int32_id = StringId('int32')                   # 0xc7cb2752

#
## DC File Structures
#

def read_u32(fp):
  return int.from_bytes(fp.read(4), byteorder='little')

def read_i32(fp):
  return int.from_bytes(fp.read(4), byteorder='little', signed=True)

def read_float(fp):
  return struct.unpack('f', fp.read(4))[0]

class DcDescriptor:
  def __init__(self, fp):
    self.start = read_u32(fp)
    read_u32(fp)
    self.end = read_u32(fp)
    read_u32(fp)


class DcDefinition:
  def __init__(self, fp):
    self.nameId = read_u32(fp)
    self.typeId = read_u32(fp)
    self.offset = read_u32(fp)
    self.unk = read_u32(fp)


class DcHeader:
  def __init__(self, fp):
    self.magic = fp.read(4)
    self.unk1 = read_u32(fp)
    self.reloc = read_u32(fp)
    self.unk2 = read_u32(fp)
    self.unk3 = read_u32(fp)
    self.defCount = read_u32(fp)
    self.defTableOff = read_u32(fp)
    self.unk4 = read_u32(fp)

#
## DC Instruction Decoder
#

inst_map = {
  0: "return",
  1: "intAdd",  # (+ a b)
  2: "intSub",  # (- a b)
  3: "intMul",  # (* a b)
  4: "intDiv",  # (/ a b)
  5: "floatAdd",  # (+ a b)
  6: "floatSub",  # (- a b)
  7: "floatMul",  # (* a b)
  8: "floatDiv",  # (/ a b)
  9: "loadStaticInt", 
  0xA: "loadStaticFloat",
  0xB: "loadStaticPointer",
  0xC: "loadImm",
  0xD: "loadInt",
  0xE: "loadFloat",
  0xF: "loadPointer",
  0x10: "storeInt",
  0x11: "storeFloat",
  0x12: "storePointer",
  0x13: "lookupInt",
  0x14: "lookupFloat",
  0x15: "lookupPointer",
  0x16: "moveInt",
  0x17: "moveFloat",
  0x18: "movePointer",
  0x19: "castInteger",
  0x1A: "castFloat",
  0x1B: "call",     # Call script function
  0x1C: "callFf",   # Call native function
  0x1D: "cmpEqual", # (= a b)
  0x1E: "cmpGt",    # (> a b)
  0x1F: "cmpGtEqual", # (>= a b)
  0x20: "cmpLt",      # (< a b)
  0x21: "cmpLtEqual", # (<= a b)
  0x22: "cmpFloatEqual",  # (= a b)
  0x23: "cmpFloatGt",     # (> a b)
  0x24: "cmpFloatGtEqual",  # (>= a b)
  0x25: "cmpFloatLt",       # (< a b) 
  0x26: "cmpFloatLtEqual",  # (<= a b)
  0x27: "intMod",   # (mod a)
  0x28: "floatMod", # (mod a)
  0x29: "intAbs",   # (abs a)
  0x2A: "floatAbs", # (abs a)
  0x2D: "branch",
  0x2E: "branchIf",     # (if a)
  0x2F: "branchIfNot",  # (if (not a))
  0x30: "opLogNot", # (not a)
  0x31: "opBitAnd", # (logand a b)
  0x32: "opBitNot", # (lognot a b)
  0x33: "opBitOr",  # (logior a b)
  0x34: "opBitXor", # (logxor a b)
  0x35: "opBitNor", # (lognor a)
  0x36: "opLogAnd", # (and a b)
  0x37: "opLogOr",  # (or a b)
  0x38: "intNeg",
  0x39: "floatNeg",
  0x3A: "loadParmCnt",
  0x3B: "intAddImm",
  0x3C: "intSubImm",
  0x3D: "intMulImm",
  0x3E: "intDivImm",
  0x3F: "loadStaticI32Imm",
  0x40: "loadStaticFloatImm",
  0x41: "loadStaticPointerImm",
  0x42: "intAsh",
  0x43: "move",
  0x44: "loadStaticU32Imm",
  0x45: "loadStaticI8Imm",
  0x46: "loadStaticU8Imm",
  0x47: "loadStaticI16Imm",
  0x48: "loadStaticU16Imm",
  0x49: "loadStaticI64Imm",
  0x4A: "loadStaticU64Imm"
}

sid_list = {}
native_table = {} # definitions from native functions
import_table = {} # definitions from imports
local_table = {}  # defintiions from this binary

def get_pointer_ref(hashid):
  fmt = "=>{}:{}"
  nat = native_table.get(hashid)
  if nat:
    return fmt.format("NATIVE", nat)
  imp = import_table.get(hashid)
  if imp:
    return fmt.format("IMPORT", imp)
  loc = local_table.get(hashid)
  if loc:
    return fmt.format("LOCAL", loc)
  return ""

def print_opLogNot(fp, name, inst, code, data):
  s = "{} r{}, r{}".format(name, inst[1], inst[2])
  cmt = "r{} = -(r{} == 0)".format(inst[1], inst[2])
  return (s, cmt)

def print_opBitAnd(fp, name, inst, code, data):
  s = "{} r{}, r{}, r{}".format(name, inst[1], inst[2], inst[3])
  cmt = "r{} = r{} & r{}".format(inst[1], inst[2], inst[3])
  return (s, cmt)

def print_opBitNot(fp, name, inst, code, data):
  s = "{} r{}, r{}".format(name, inst[1], inst[2])
  cmt = "r{} = ~r{}".format(inst[1], inst[2])
  return (s, cmt)

def print_opBitOr(fp, name, inst, code, data):
  s = "{} r{}, r{}, r{}".format(name, inst[1], inst[2], inst[3])
  cmt = "r{} = r{} | r{}".format(inst[1], inst[2], inst[3])
  return (s, cmt)

def print_opBitXor(fp, name, inst, code, data):
  s = "{} r{}, r{}, r{}".format(name, inst[1], inst[2], inst[3])
  cmt = "r{} = r{} ^ r{}".format(inst[1], inst[2], inst[3])
  return (s, cmt)

def print_opBitNor(fp, name, inst, code, data):
  s = "{} r{}, r{}, r{}".format(name, inst[1], inst[2], inst[3])
  cmt = "r{} = ~(r{} | r{})".format(inst[1], inst[2], inst[3])
  return (s, cmt)

def print_return(fp, name, inst, code, data):
  s = "{} r{}, r{}".format(name, inst[1], inst[2])
  return (s, None)

def print_cmpFloatGtEqual(fp, name, inst, code, data):
  s = "{} r{}, r{}, r{}".format(name, inst[1], inst[2], inst[3])
  cmt = "r{} = r{} >= r{}".format(inst[1], inst[2], inst[3])
  return (s, cmt)

def print_cmpEqual(fp, name, inst, code, data):
  s = "{} r{}, r{}, r{}".format(name, inst[1], inst[2], inst[3])
  cmt = "r{} = r{} == r{}".format(inst[1], inst[2], inst[3])
  return (s, cmt)

def print_cmpGt(fp, name, inst, code, data):
  s = "{} r{}, r{}, r{}".format(name, inst[1], inst[2], inst[3])
  cmt = "r{} = r{} > r{}".format(inst[1], inst[2], inst[3])
  return (s, cmt)

def print_cmpLt(fp, name, inst, code, data):
  s = "{} r{}, r{}, r{}".format(name, inst[1], inst[2], inst[3])
  cmt = "r{} = r{} < r{}".format(inst[1], inst[2], inst[3])
  return (s, cmt)

def print_cmpFloatGt(fp, name, inst, code, data):
  s = "{} r{}, r{}, r{}".format(name, inst[1], inst[2], inst[3])
  cmt = "r{} = r{} > r{}".format(inst[1], inst[2], inst[3])
  return (s, cmt)

def print_cmpFloatLt(fp, name, inst, code, data):
  s = "{} r{}, r{}, r{}".format(name, inst[1], inst[2], inst[3])
  cmt = "r{} = r{} < r{}".format(inst[1], inst[2], inst[3])
  return (s, cmt)

def print_branch(fp, name, inst, code, data):
  off = inst[1] | inst[3] << 8
  s = "{} 0x{:08X}".format(name, code + off * 0x4)
  cmt = "goto 0x{:08X}".format(code + off * 0x4)
  return (s, cmt)

def print_branchIf(fp, name, inst, code, data):
  off = inst[1] | inst[3] << 8
  s = "{} r{}, 0x{:08X}".format(name, inst[2], code + off * 0x4)
  cmt = "if (r{}) goto 0x{:08X}".format(inst[2], code + off * 0x4)
  return (s, cmt)

def print_branchIfNot(fp, name, inst, code, data):
  off = inst[1] | inst[3] << 8
  s = "{} r{}, 0x{:08X}".format(name, inst[2], code + off * 0x4)
  cmt = "if (!r{}) goto 0x{:08X}".format(inst[2], code + off * 0x4)
  return (s, cmt)

def print_intAdd(fp, name, inst, code, data):
  s = "{} r{}, r{}, r{}".format(name, inst[1], inst[2], inst[3])
  cmt = "r{} = r{} + r{}".format(inst[1], inst[2], inst[3])
  return (s, cmt)

def print_intSub(fp, name, inst, code, data):
  s = "{} r{}, r{}, r{}".format(name, inst[1], inst[2], inst[3])
  cmt = "r{} = r{} - r{}".format(inst[1], inst[2], inst[3])
  return (s, cmt)

def print_intMul(fp, name, inst, code, data):
  s = "{} r{}, r{}, r{}".format(name, inst[1], inst[2], inst[3])
  cmt = "r{} = r{} * r{}".format(inst[1], inst[2], inst[3])
  return (s, cmt)

def print_intDiv(fp, name, inst, code, data):
  s = "{} r{}, r{}, r{}".format(name, inst[1], inst[2], inst[3])
  cmt = "r{} = r{} / r{}".format(inst[1], inst[2], inst[3])
  return (s, cmt)

def print_floatAdd(fp, name, inst, code, data):
  s = "{} r{}, r{}, r{}".format(name, inst[1], inst[2], inst[3])
  cmt = "r{} = r{} + r{}".format(inst[1], inst[2], inst[3])
  return (s, cmt)

def print_floatSub(fp, name, inst, code, data):
  s = "{} r{}, r{}, r{}".format(name, inst[1], inst[2], inst[3])
  cmt = "r{} = r{} - r{}".format(inst[1], inst[2], inst[3])
  return (s, cmt)

def print_floatDiv(fp, name, inst, code, data):
  s = "{} r{}, r{}, r{}".format(name, inst[1], inst[2], inst[3])
  cmt = "r{} = r{} / r{}".format(inst[1], inst[2], inst[3])
  return (s, cmt)

def print_floatMul(fp, name, inst, code, data):
  s = "{} r{}, r{}, r{}".format(name, inst[1], inst[2], inst[3])
  cmt = "r{} = r{} * r{}".format(inst[1], inst[2], inst[3])
  return (s, cmt)

def print_lookupPointer(fp, name, inst, code, data):
  s = "{} r{}, data[{}]".format(name, inst[1], inst[2])
  fp.seek(data + (inst[2] * 8))
  hashid = read_u32(fp)
  cmt = "r{} = StringId(0x{:08x})".format(inst[1], hashid)
  value = get_pointer_ref(hashid)
  if value:
    cmt += value
  return (s, cmt)

def print_loadStaticU32Imm(fp, name, inst, code, data):
  s = "{} r{}, data[{}]".format(name, inst[1], inst[2])
  fp.seek(data + (inst[2] * 8))
  value = read_u32(fp)
  cmt = "r{} = {} (0x{:08x})".format(inst[1], value, value)
  return (s, cmt)

def print_loadStaticI32Imm(fp, name, inst, code, data):
  s = "{} r{}, data[{}]".format(name, inst[1], inst[2])
  fp.seek(data + (inst[2] * 8))
  svalue = read_i32(fp)
  fp.seek(data + (inst[2] * 8))
  value = read_u32(fp)
  cmt = "r{} = {} (0x{:8x})".format(inst[1], svalue, value)
  return (s, cmt)

def print_loadStaticFloatImm(fp, name, inst, code, data):
  s = "{} r{}, data[{}]".format(name, inst[1], inst[2])
  fp.seek(data + (inst[2] * 8))
  value = read_float(fp)
  cmt = "r{} = {}f".format(inst[1], value)
  return (s, cmt)
  
def print_loadStaticPointerImm(fp, name, inst, code, data):
  s = "{} r{}, data[{}]".format(name, inst[1], inst[2])
  fp.seek(data + (inst[2] * 8))
  value = read_u32(fp)
  fp.seek(value)
  d = bytearray()
  c = fp.read(1)
  while c != b'\0':
    d += c
    c = fp.read(1)
  p = d.decode('ascii').replace("\n", "\\n")
  cmt = "r{} = 0x{:08x} (\"{}\")".format(inst[1], value, p)
  return (s, cmt)

def print_loadImm(fp, name, inst, code, data):
  s = "{} r{}, 0x{:04x}".format(name, inst[1], (inst[2] | inst[3] << 8))
  cmt = "r{} = {}".format(inst[1], inst[3] << 8 | inst[2])
  return (s, cmt)

def print_intAddImm(fp, name, inst, code, data):
  s = "{} r{}, r{}, 0x{:02x}".format(name, inst[1], inst[2], inst[3])
  cmt = "r{} = r{} + {}".format(inst[1], inst[2], inst[3])
  return (s,cmt)

def print_floatAbs(fp, name, inst, code, data):
  s = "{} r{}, r{}".format(name, inst[1], inst[2])
  cmt = "r{} = Abs(r{})".format(inst[1], inst[2])
  return (s, cmt)

def print_move(fp, name, inst, code, data):
  s = ("{} r{}, r{}").format(name, inst[1], inst[2])
  cmt = "r{} = r{}".format(inst[1], inst[2])
  return (s, cmt)

def print_call(fp, name, inst, code, data):
  s = "{} r{}, r{}, {}".format(name, inst[1], inst[2], inst[3])
  return (s, None)

def print_callFf(fp, name, inst, code, data):
  s = "{} r{}, r{}, {}".format(name, inst[1], inst[2], inst[3])
  return (s, None)

class DcDisassembler:
  def __init__(self, fp):
    self.fp = fp
    self.dcHeader = None
    self.defTable = []
    self._read_header()
    self._read_fntable()

  def _read_header(self):
    self.dcHeader = DcHeader(fp)
    
  def _read_fntable(self):
    for i in range(self.dcHeader.defCount):
      definition = DcDefinition(self.fp)
      self.defTable.append(definition)
    self.defTable.sort(key=lambda d: d.offset)
      
  def disassemble(self):
    for definition in self.defTable:
      # only disassemble lambdas or functions
      if definition.typeId in (script_lambda_id, function_id):
        funcName = local_table.get(definition.nameId)
        self.fp.seek(definition.offset)
        descriptor = DcDescriptor(self.fp)
        if not funcName:
          funcName = "func_{:X}".format(descriptor.start)
        print("0x{:08X}:".format(descriptor.start))
        print("0x{:08X}: {} # 0x{:08x}".format(descriptor.start, funcName.ljust(51), 
          definition.nameId))
        self._disassemble_lambda(descriptor, funcName)
      
  def _disassemble_lambda(self, descriptor, funcName):
    # print("0x{:08X}:".format(descriptor.start))
    # if funcName:
    #   print("0x{:08X}: {}".format(descriptor.start, funcName))
    # else:
    #   print("0x{:08X}: func_{:x}".format(descriptor.start, descriptor.start))
    for instOff in range(descriptor.start, descriptor.end, 4):
      self.fp.seek(instOff)
      inst = self.fp.read(4)
      self._print_inst(instOff, inst, descriptor.start, descriptor.end)
      #if inst[0] == 0:
      #  break

  def _print_inst(self, offset, inst, code, data):
    # Print offset and bytes
    print("0x{:08X}: ".format(offset) + 
      ("{:02X} " * 4).format(inst[0], inst[1], inst[2], inst[3]), end="")
    name = inst_map.get(inst[0])
    if not name:
      print()
      return
    printer = globals().get("print_" + name)
    if not printer:
      print(name + " r{}, r{}, r{}".format(inst[1], inst[2], inst[3]))
      return
    l = printer(self.fp, name, inst, code, data)
    print(l[0].ljust(40), end="")
    if l[1]:
      print("# {}".format(l[1]))
    else:
      print()


def load_dci(fp):
  text = fp.read()
  exports = re.search(r"\(export ([a-zA-Z0-9+-=\?!>\*]*\s?)*", text)
  if exports:
    for exp in exports[0].split()[1:]:
      local_table[StringId(exp)] = exp
  # TODO: imports name .bin files
  # imports = re.search(r"\(import ([a-zA-Z0-9+-=\?!>\*]*\s?)*", text)
  # if imports:
  #   for imp in imports[0].split()[1:]:
  #     import_table[StringId(imp)] = imp

  
def load_sid(fp):
  lineno = 1
  for line in fp.readlines():
    entry = line.split()
    if len(entry) != 2:
      print("ERROR: Invalid entry at line {}: format is <hashid> <string>"
        .format(lineno))
      continue
    if len(entry[0]) != 8:
      print("ERROR: Invalid hash id at line {}: must be 8 characters"
        .format(lineno))
      continue
    hashid = 0
    try:
      hashid = int(entry[0], 16)
    except:
      print("ERROR: Invalid hash id at line {}: not a valid hex value"
        .format(lineno))
      continue
    native_table[hashid] = entry[1]
    lineno += 1
  
  
if __name__ == "__main__":
  if len(sys.argv) != 2:
    print(f"Usage: {sys.argv[0]} <script file>")
    sys.exit()
  exports = None
  dci = sys.argv[1].split(".")[0] + ".dci"
  if os.path.exists(dci):
    with open(dci, 'r') as fp:
      load_dci(fp)
  if os.path.exists("sids.txt"):
    with open("sids.txt", 'r') as fp:
      load_sid(fp)
  with open(sys.argv[1], 'rb') as fp:
    disassembler = DcDisassembler(fp)
    disassembler.disassemble()