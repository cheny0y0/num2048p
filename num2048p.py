#!/usr/bin/env python3
# coding=UTF-8
#
# Copyright (c) 2022, 2026 cheny0y0
#
#   This program is free software: you can redistribute it and/or modify it
# under the terms of the GNU Lesser General Public License as published by the
# Free Software Foundation, either version 3 of the License, or (at your
# option) any later version.
#
#   This program is distributed in the hope that it will be useful, but WITHOUT
# ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
# FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more
# details.
#
#   You should have received a copy of the GNU Lesser General Public License
# along with this program. If not, see <https://www.gnu.org/licenses/>.

import sys
import json
import os
import random


TRUSTED_VALUES = {
    "ArithmeticError": ArithmeticError,
    "AssertionError": AssertionError,
    "AttributeError": AttributeError,
    "BaseException": BaseException,
    "BaseExceptionGroup": BaseExceptionGroup,
    "BytesWarning": BytesWarning,
    "DeprecationWarning": DeprecationWarning,
    "EOFError": EOFError,
    "...": ...,
    "EncodingWarning": EncodingWarning,
    "EnvironmentError": EnvironmentError,
    "Exception": Exception,
    "ExceptionGroup": ExceptionGroup,
    "FileExistsError": FileExistsError,
    "FileNotFoundError": FileNotFoundError,
    "FloatingPointError": FloatingPointError,
    "FutureWarning": FutureWarning,
    "GeneratorExit": GeneratorExit,
    "IndexError": IndexError,
    "IsADirectoryError": IsADirectoryError,
    "KeyError": KeyError,
    "KeyboardInterrupt": KeyboardInterrupt,
    "LookupError": LookupError,
    "MemoryError": MemoryError,
    "NameError": NameError,
    "None": None,
    "NotADirectoryError": NotADirectoryError,
    "NotImplemented": NotImplemented,
    "NotImplementedError": NotImplementedError,
    "OSError": OSError,
    "OverflowError": OverflowError,
    "PendingDeprecationWarning": PendingDeprecationWarning,
    "PermissionError": PermissionError,
    "RecursionError": RecursionError,
    "ReferenceError": ReferenceError,
    "ResourceWarning": ResourceWarning,
    "RuntimeError": RuntimeError,
    "RuntimeWarning": RuntimeWarning,
    "StopAsyncIteration": StopAsyncIteration,
    "StopIteration": StopIteration,
    "SystemError": SystemError,
    "SystemExit": SystemExit,
    "TypeError": TypeError,
    "UnicodeDecodeError": UnicodeDecodeError,
    "UnicodeEncodeError": UnicodeEncodeError,
    "UnicodeError": UnicodeError,
    "UnicodeTranslateError": UnicodeTranslateError,
    "UnicodeWarning": UnicodeWarning,
    "UserWarning": UserWarning,
    "ValueError": ValueError,
    "Warning": Warning,
    "ZeroDivisionError": ZeroDivisionError,
    "abs": abs,
    "aiter": aiter,
    "all": all,
    "anext": anext,
    "any": any,
    "ascii": ascii,
    "bin": bin,
    "bool": bool,
    "bytearray": bytearray,
    "bytes": bytes,
    "callable": callable,
    "chr": chr,
    "classmethod": classmethod,
    "complex": complex,
    "dict": dict,
    "dir": dir,
    "divmod": divmod,
    "enumerate": enumerate,
    "filter": filter,
    "float": float,
    "format": format,
    "frozenset": frozenset,
    "hasattr": hasattr,
    "hash": hash,
    "hex": hex,
    "input": input,
    "int": int,
    "isinstance": isinstance,
    "issubclass": issubclass,
    "iter": iter,
    "len": len,
    "list": list,
    "map": map,
    "max": max,
    "memoryview": memoryview,
    "min": min,
    "next": next,
    "object": object,
    "oct": oct,
    "open": open,
    "ord": ord,
    "pow": pow,
    "print": print,
    "property": property,
    "range": range,
    "repr": repr,
    "reversed": reversed,
    "round": round,
    "set": set,
    "slice": slice,
    "sorted": sorted,
    "staticmethod": staticmethod,
    "str": str,
    "sum": sum,
    "super": super,
    "tuple": tuple,
    "type": type,
    "vars": vars,
    "zip": zip,
    "str.capitalize": str.capitalize,
    "str.casefold": str.casefold,
    "str.center": str.center,
    "str.count": str.count,
    "str.encode": str.encode,
    "str.endswith": str.endswith,
    "str.expandtabs": str.expandtabs,
    "str.find": str.find,
    "str.format": str.format,
    "str.format_map": str.format_map,
    "str.index": str.index,
    "str.isalnum": str.isalnum,
    "str.isalpha": str.isalpha,
    "str.isascii": str.isascii,
    "str.isdecimal": str.isdecimal,
    "str.isdigit": str.isdigit,
    "str.isidentifier": str.isidentifier,
    "str.islower": str.islower,
    "str.isnumeric": str.isnumeric,
    "str.isprintable": str.isprintable,
    "str.isspace": str.isspace,
    "str.istitle": str.istitle,
    "str.isupper": str.isupper,
    "str.join": str.join,
    "str.ljust": str.ljust,
    "str.lower": str.lower,
    "str.lstrip": str.lstrip,
    "str.maketrans": str.maketrans,
    "str.partition": str.partition,
    "str.removeprefix": str.removeprefix,
    "str.removesuffix": str.removesuffix,
    "str.replace": str.replace,
    "str.rfind": str.rfind,
    "str.rindex": str.rindex,
    "str.rjust": str.rjust,
    "str.rpartition": str.rpartition,
    "str.rsplit": str.rsplit,
    "str.rstrip": str.rstrip,
    "str.split": str.split,
    "str.splitlines": str.splitlines,
    "str.startswith": str.startswith,
    "str.strip": str.strip,
    "str.swapcase": str.swapcase,
    "str.title": str.title,
    "str.translate": str.translate,
    "str.upper": str.upper,
    "str.zfill": str.zfill,
    "int.bit_count": int.bit_count,
    "int.bit_length": int.bit_length,
    "int.from_bytes": int.from_bytes,
    "int.to_bytes": int.to_bytes,
    "float.as_integer_ratio": float.as_integer_ratio,
    "float.fromhex": float.fromhex,
    "float.hex": float.hex,
    "float.is_integer": float.is_integer,
    "complex.conjugate": complex.conjugate,
    "complex.imag": complex.imag,
    "complex.real": complex.real,
    "bytes.capitalize": bytes.capitalize,
    "bytes.center": bytes.center,
    "bytes.count": bytes.count,
    "bytes.decode": bytes.decode,
    "bytes.endswith": bytes.endswith,
    "bytes.expandtabs": bytes.expandtabs,
    "bytes.find": bytes.find,
    "bytes.fromhex": bytes.fromhex,
    "bytes.hex": bytes.hex,
    "bytes.index": bytes.index,
    "bytes.isalnum": bytes.isalnum,
    "bytes.isalpha": bytes.isalpha,
    "bytes.isascii": bytes.isascii,
    "bytes.isdigit": bytes.isdigit,
    "bytes.islower": bytes.islower,
    "bytes.isspace": bytes.isspace,
    "bytes.istitle": bytes.istitle,
    "bytes.isupper": bytes.isupper,
    "bytes.join": bytes.join,
    "bytes.ljust": bytes.ljust,
    "bytes.lower": bytes.lower,
    "bytes.lstrip": bytes.lstrip,
    "bytes.maketrans": bytes.maketrans,
    "bytes.partition": bytes.partition,
    "bytes.removeprefix": bytes.removeprefix,
    "bytes.removesuffix": bytes.removesuffix,
    "bytes.replace": bytes.replace,
    "bytes.rfind": bytes.rfind,
    "bytes.rindex": bytes.rindex,
    "bytes.rjust": bytes.rjust,
    "bytes.rpartition": bytes.rpartition,
    "bytes.rsplit": bytes.rsplit,
    "bytes.rstrip": bytes.rstrip,
    "bytes.split": bytes.split,
    "bytes.splitlines": bytes.splitlines,
    "bytes.startswith": bytes.startswith,
    "bytes.strip": bytes.strip,
    "bytes.swapcase": bytes.swapcase,
    "bytes.title": bytes.title,
    "bytes.translate": bytes.translate,
    "bytes.upper": bytes.upper,
    "bytes.zfill": bytes.zfill,
    "list.append": list.append,
    "list.clear": list.clear,
    "list.copy": list.copy,
    "list.count": list.count,
    "list.extend": list.extend,
    "list.index": list.index,
    "list.insert": list.insert,
    "list.pop": list.pop,
    "list.remove": list.remove,
    "list.reverse": list.reverse,
    "list.sort": list.sort,
    "tuple.count": tuple.count,
    "tuple.index": tuple.index,
    "set.add": set.add,
    "set.clear": set.clear,
    "set.copy": set.copy,
    "set.difference_update": set.difference_update,
    "set.discard": set.discard,
    "set.intersection_update": set.intersection_update,
    "set.isdisjoint": set.isdisjoint,
    "set.issubset": set.issubset,
    "set.issuperset": set.issuperset,
    "set.pop": set.pop,
    "set.remove": set.remove,
    "set.symmetric_difference_update": set.symmetric_difference_update,
    "set.update": set.update,
    "frozenset.copy": frozenset.copy,
    "frozenset.isdisjoint": frozenset.isdisjoint,
    "frozenset.issubset": frozenset.issubset,
    "frozenset.issuperset": frozenset.issuperset,
    "dict.clear": dict.clear,
    "dict.copy": dict.copy,
    "dict.fromkeys": dict.fromkeys,
    "dict.get": dict.get,
    "dict.items": dict.items,
    "dict.keys": dict.keys,
    "dict.pop": dict.pop,
    "dict.popitem": dict.popitem,
    "dict.setdefault": dict.setdefault,
    "dict.update": dict.update,
    "dict.values": dict.values,
    "random.betavariate": random.betavariate,
    "random.binomialvariate": random.binomialvariate,
    "random.choice": random.choice,
    "random.choices": random.choices,
    "random.expovariate": random.expovariate,
    "random.gammavariate": random.gammavariate,
    "random.gauss": random.gauss,
    "random.getrandbits": random.getrandbits,
    "random.getstate": random.getstate,
    "random.lognormvariate": random.lognormvariate,
    "random.normalvariate": random.normalvariate,
    "random.paretovariate": random.paretovariate,
    "random.randbytes": random.randbytes,
    "random.randint": random.randint,
    "random.random": random.random,
    "random.randrange": random.randrange,
    "random.sample": random.sample,
    "random.seed": random.seed,
    "random.setstate": random.setstate,
    "random.shuffle": random.shuffle,
    "random.triangular": random.triangular,
    "random.uniform": random.uniform,
    "random.vonmisesvariate": random.vonmisesvariate,
    "random.weibullvariate": random.weibullvariate
}


def eval_expression(expr, extra_trusted=None) :
    if isinstance(expr, (int, float, str)) :
        return expr
    if isinstance(expr, list) :
        res = []
        for i in expr :
            res.append(eval_expression(i))
        return res
    if not isinstance(expr, dict) :
        assert False
    operation = expr["operation"]
    if extra_trusted is None :
        extra_trusted = {}
    if operation == "+" :
        if "left" in expr and "right" in expr :
            if "arg" in expr :
                raise ValueError('Ambiguous expression for operation "+"')
            return eval_expression(expr["left"], extra_trusted) + \
                   eval_expression(expr["right"], extra_trusted)
        if "arg" in expr :
            return +eval_expression(expr["arg"], extra_trusted)
        raise ValueError(
            'Missing "arg", or "left" and "right" for operation "+"'
        )
    if operation == "-" :
        if "left" in expr and "right" in expr :
            if "arg" in expr :
                raise ValueError('Ambiguous expression for operation "-"')
            return eval_expression(expr["left"], extra_trusted) - \
                   eval_expression(expr["right"], extra_trusted)
        if "arg" in expr :
            return -eval_expression(expr["arg"], extra_trusted)
        raise ValueError(
            'Missing "arg", or "left" and "right" for operation "-"'
        )
    if operation == "~" :
        if "arg" in expr:
            return ~eval_expression(expr["arg"], extra_trusted)
        raise ValueError('Missing "arg" for operation "~"')
    if operation == "not" :
        if "arg" in expr:
            return not eval_expression(expr["arg"], extra_trusted)
        raise ValueError('Missing "arg" for operation "not"')
    if operation == "*" :
        if "left" in expr and "right" in expr :
            return eval_expression(expr["left"], extra_trusted) * \
                   eval_expression(expr["right"], extra_trusted)
        raise ValueError('Missing "left" and "right" for operation "*"')
    if operation == "/" :
        if "left" in expr and "right" in expr :
            return eval_expression(expr["left"], extra_trusted) / \
                   eval_expression(expr["right"], extra_trusted)
        raise ValueError('Missing "left" and "right" for operation "/"')
    if operation == "%" :
        if "left" in expr and "right" in expr :
            return eval_expression(expr["left"], extra_trusted) % \
                   eval_expression(expr["right"], extra_trusted)
        raise ValueError('Missing "left" and "right" for operation "%"')
    if operation == "//" :
        if "left" in expr and "right" in expr :
            return eval_expression(expr["left"], extra_trusted) // \
                   eval_expression(expr["right"], extra_trusted)
        raise ValueError('Missing "left" and "right" for operation "//"')
    if operation == "**" :
        if "left" in expr and "right" in expr :
            return eval_expression(expr["left"], extra_trusted) ** \
                   eval_expression(expr["right"], extra_trusted)
        raise ValueError('Missing "left" and "right" for operation "**"')
    if operation == "&" :
        if "left" in expr and "right" in expr :
            return eval_expression(expr["left"], extra_trusted) & \
                   eval_expression(expr["right"], extra_trusted)
        raise ValueError('Missing "left" and "right" for operation "&"')
    if operation == "|" :
        if "left" in expr and "right" in expr :
            return eval_expression(expr["left"], extra_trusted) | \
                   eval_expression(expr["right"], extra_trusted)
        raise ValueError('Missing "left" and "right" for operation "|"')
    if operation == "^" :
        if "left" in expr and "right" in expr :
            return eval_expression(expr["left"], extra_trusted) ^ \
                   eval_expression(expr["right"], extra_trusted)
        raise ValueError('Missing "left" and "right" for operation "^"')
    if operation == "@" :
        if "left" in expr and "right" in expr :
            return eval_expression(expr["left"], extra_trusted) @ \
                   eval_expression(expr["right"], extra_trusted)
        raise ValueError('Missing "left" and "right" for operation "@"')
    if operation == "==" :
        if "left" in expr and "right" in expr :
            return eval_expression(expr["left"], extra_trusted) == \
                   eval_expression(expr["right"], extra_trusted)
        raise ValueError('Missing "left" and "right" for operation "=="')
    if operation == "<" :
        if "left" in expr and "right" in expr :
            return eval_expression(expr["left"], extra_trusted) < \
                   eval_expression(expr["right"], extra_trusted)
        raise ValueError('Missing "left" and "right" for operation "<"')
    if operation == "<=" :
        if "left" in expr and "right" in expr :
            return eval_expression(expr["left"], extra_trusted) <= \
                   eval_expression(expr["right"], extra_trusted)
        raise ValueError('Missing "left" and "right" for operation "<="')
    if operation == ">" :
        if "left" in expr and "right" in expr :
            return eval_expression(expr["left"], extra_trusted) > \
                   eval_expression(expr["right"], extra_trusted)
        raise ValueError('Missing "left" and "right" for operation ">"')
    if operation == ">=" :
        if "left" in expr and "right" in expr :
            return eval_expression(expr["left"], extra_trusted) >= \
                   eval_expression(expr["right"], extra_trusted)
        raise ValueError('Missing "left" and "right" for operation ">="')
    if operation == "!=" :
        if "left" in expr and "right" in expr :
            return eval_expression(expr["left"], extra_trusted) != \
                   eval_expression(expr["right"], extra_trusted)
        raise ValueError('Missing "left" and "right" for operation "!="')
    if operation == "in" :
        if "left" in expr and "right" in expr :
            return eval_expression(expr["left"], extra_trusted) in \
                   eval_expression(expr["right"], extra_trusted)
        raise ValueError('Missing "left" and "right" for operation "in"')
    if operation == "not in" :
        if "left" in expr and "right" in expr :
            return eval_expression(expr["left"], extra_trusted) not in \
                   eval_expression(expr["right"], extra_trusted)
        raise ValueError('Missing "left" and "right" for operation "not in"')
    if operation == "is" :
        if "left" in expr and "right" in expr :
            return eval_expression(expr["left"], extra_trusted) is \
                   eval_expression(expr["right"], extra_trusted)
        raise ValueError('Missing "left" and "right" for operation "is"')
    if operation == "is not" :
        if "left" in expr and "right" in expr :
            return eval_expression(expr["left"], extra_trusted) is not \
                   eval_expression(expr["right"], extra_trusted)
        raise ValueError('Missing "left" and "right" for operation "is not"')
    if operation == "and" :
        if "left" in expr and "right" in expr :
            return eval_expression(expr["left"], extra_trusted) and \
                   eval_expression(expr["right"], extra_trusted)
        raise ValueError('Missing "left" and "right" for operation "and"')
    if operation == "or" :
        if "left" in expr and "right" in expr :
            return eval_expression(expr["left"], extra_trusted) or \
                   eval_expression(expr["right"], extra_trusted)
        raise ValueError('Missing "left" and "right" for operation "or"')
    if operation == "if" :
        if "cond" in expr and "left" in expr and "right" in expr :
            return eval_expression(expr["left"], extra_trusted) \
                   if eval_expression(expr["cond"], extra_trusted) \
                   else eval_expression(expr["right"], extra_trusted)
        raise ValueError(
            'Missing "cond" and "left" and "right" for operation "if"'
        )
    if operation == "getitem" :
        if "arg" in expr and "index" in expr :
            return eval_expression(expr["arg"], extra_trusted)[
                eval_expression(expr["index"], extra_trusted)
            ]
        raise ValueError('Missing "arg" and "index" for operation "getitem"')
    if operation == "call" :
        if "callable" in expr :
            return eval_expression(expr["callable"], extra_trusted)(*(
                eval_expression(expr["args"], extra_trusted) if "args" in expr
                else ()
            ), **(
                eval_expression(expr["kwargs"], extra_trusted)
                if "kwargs" in expr else {}
            ))
        raise ValueError('Missing "callable" for operation "call"')
    if operation == "get_trusted" :
        if "name" in expr :
            if expr["name"] in extra_trusted :
                return extra_trusted[expr["name"]]
            if expr["name"] in TRUSTED_VALUES :
                return TRUSTED_VALUES[expr["name"]]
            raise ValueError("Untrusted name "+repr(expr["name"]))
        raise ValueError('Missing "name" for operation "get_trusted"')
    raise ValueError("Unrecognized operation "+repr(operation))


PORTABLE = True
config = {
    "h_border": "-",
    "v_border": "|",
    "cross_border": "+",
    "blank_skin": " ",
    "checkerboard_width": None,
    "checkerboard_height": None,
    "block_add_function": {
        "operation": "*",
        "left": {
            "operation": "get_trusted",
            "name": "x"
        },
        "right": 2
    },
    "score_merge_function": {
        "operation": "+",
        "left": {
            "operation": "get_trusted",
            "name": "original_score"
        },
        "right": {
            "operation": "*",
            "left": {
                "operation": "get_trusted",
                "name": "x"
            },
            "right": 2
        }
    },
    "first_generate_order": [
        {
            "key": {
                "operation": "call",
                "callable": {
                    "operation": "get_trusted",
                    "name": "tuple"
                },
                "args": [[1, 1]]
            },
            "value": 4
        },
        {
            "key": {
                "operation": "call",
                "callable": {
                    "operation": "get_trusted",
                    "name": "tuple"
                },
                "args": [[2, 2]]
            },
            "value": 1
        }
    ],
    "next_generate_order": [
        {
            "key": 1,
            "value": 4
        },
        {
            "key": 2,
            "value": 1
        }
    ],
    "initial_score": 0,
    "identity_check": {
        "operation": "==",
        "left": {
            "operation": "get_trusted",
            "name": "x"
        },
        "right": {
            "operation": "get_trusted",
            "name": "y"
        }
    }
} # type: dict

try :
    with open("num2048p.json" if PORTABLE else
              os.path.expanduser("~/.num2048p"), encoding="utf-8") as cfgfile :
        config.update(json.load(cfgfile))
except FileNotFoundError :
    pass

h_border = config["h_border"]
v_border = config["v_border"]
cross_border = config["cross_border"]
blank_skin = config["blank_skin"]
cwidth = config["checkerboard_width"]
cheight = config["checkerboard_height"]
block_add_function = config["block_add_function"]
score_merge_function = config["score_merge_function"]
first_generate_order = {eval_expression(i["key"]): eval_expression(i["value"])
                        for i in config["first_generate_order"]}
next_generate_order = {eval_expression(i["key"]): eval_expression(i["value"])
                       for i in config["next_generate_order"]}
score = eval_expression(config["initial_score"])
identity_check = config["identity_check"]

if cwidth is None :
    while 1 :
        cwidth = input("Please input the checkerboard's width:")
        try :
            cwidth = int(cwidth)
            if cwidth > 0 :
                break
            print("Value must be greater than 0. Please input another.")
        except (TypeError, ValueError) :
            print("Invalid value. Please input another.")

if cheight is None :
    while 1 :
        cheight = input("Please input the checkerboard's height:")
        try :
            cheight = int(cheight)
            if cheight > 0 :
                break
            print("Value must be greater than 0. Please input another.")
        except (TypeError, ValueError) :
            print("Invalid value. Please input another.")

print("Making checkerboard...", end="", flush=True)
checkerboard = []
for i in range(cwidth) :
    checkerboard.append([])
    for j in range(cheight) :
        checkerboard[-1].append(None)
print(" Done.")

print("Picking first generate...", end="", flush=True)
first_generate = []
for k, v in first_generate_order.items() :
    for i in range(v) :
        first_generate.append(k)
first_generate = random.choice(first_generate)
print(" Done.")

if len(first_generate) > cwidth * cheight :
    print("First generate order is too long for the checkerboard.")
    sys.exit(0)

print("First generating...", end="", flush=True)
for i in first_generate :
    while 1 :
        first_generate_a = (random.randint(0, cwidth-1), random.randint(0, cheight-1))
        if checkerboard[first_generate_a[0]][first_generate_a[1]] is None :
            checkerboard[first_generate_a[0]][first_generate_a[1]] = i
            break
print(" Done.")

def move(x) :
    global score
    ckbd = []
    for i in checkerboard :
        ckbd.append(i.copy())
    if x.lower() == "w" :
        for i in range(cwidth) :
            for j in range(cheight) :
                for k in range(cheight-j) :
                    if checkerboard[i][j] is None :
                        del checkerboard[i][j]
                        checkerboard[i].append(None)
            for j in range(cheight-1) :
                if eval_expression(identity_check, {
                    "x": checkerboard[i][j], "y": checkerboard[i][j+1]
                }) and checkerboard[i][j] is not None :
                    score = eval_expression(score_merge_function, {
                        "x": checkerboard[i][j], "original_score": score
                    })
                    checkerboard[i][j] = eval_expression(
                        block_add_function, {"x": checkerboard[i][j]}
                    )
                    checkerboard[i][j+1] = None
            for j in range(cheight) :
                for k in range(cheight-j) :
                    if checkerboard[i][j] is None :
                        del checkerboard[i][j]
                        checkerboard[i].append(None)
    elif x.lower() == "s" :
        for i in range(cwidth) :
            for j in range(cheight) :
                for k in range(cheight-j) :
                    if checkerboard[i][-1-j] is None :
                        del checkerboard[i][-1-j]
                        checkerboard[i].insert(0, None)
            for j in range(cheight-1) :
                if eval_expression(identity_check, {
                    "x": checkerboard[i][-1-j], "y": checkerboard[i][-2-j]
                }) and checkerboard[i][-1-j] is not None :
                    score = eval_expression(score_merge_function, {
                        "x": checkerboard[i][-1-j], "original_score": score
                    })
                    checkerboard[i][-1-j] = eval_expression(
                        block_add_function, {"x": checkerboard[i][-1-j]}
                    )
                    checkerboard[i][-2-j] = None
            for j in range(cheight) :
                for k in range(cheight-j) :
                    if checkerboard[i][-1-j] is None :
                        del checkerboard[i][-1-j]
                        checkerboard[i].insert(0, None)
    elif x.lower() == "a" :
        for i in range(cheight) :
            for j in range(cwidth) :
                for k in range(cwidth-j) :
                    if checkerboard[j][i] is None :
                        for l in range(cwidth-j-1) :
                            checkerboard[j+l][i] = checkerboard[j+l+1][i]
                        checkerboard[-1][i] = None
            for j in range(cwidth-1) :
                if eval_expression(identity_check, {
                    "x": checkerboard[j][i], "y": checkerboard[j+1][i]
                }) and checkerboard[j][i] is not None :
                    score = eval_expression(score_merge_function, {
                        "x": checkerboard[j][i], "original_score": score
                    })
                    checkerboard[j][i] = eval_expression(
                        block_add_function, {"x": checkerboard[j][i]}
                    )
                    checkerboard[j+1][i] = None
            for j in range(cwidth) :
                for k in range(cwidth-j) :
                    if checkerboard[j][i] is None :
                        for l in range(cwidth-j-1) :
                            checkerboard[j+l][i] = checkerboard[j+l+1][i]
                        checkerboard[-1][i] = None
    elif x.lower() == "d" :
        for i in range(cheight) :
            for j in range(cwidth) :
                for k in range(cwidth-j) :
                    if checkerboard[-1-j][i] is None :
                        for l in range(cwidth-j-1) :
                            checkerboard[-1-j-l][i] = checkerboard[-2-j-l][i]
                        checkerboard[0][i] = None
            for j in range(cwidth-1) :
                if eval_expression(identity_check, {
                    "x": checkerboard[-1-j][i], "y": checkerboard[-2-j][i]
                }) and checkerboard[-1-j][i] is not None :
                    score = eval_expression(score_merge_function, {
                        "x": checkerboard[-1-j][i], "original_score": score
                    })
                    checkerboard[-1-j][i] = eval_expression(
                        block_add_function, {"x": checkerboard[-1-j][i]}
                    )
                    checkerboard[-2-j][i] = None
            for j in range(cwidth) :
                for k in range(cwidth-j) :
                    if checkerboard[-1-j][i] is None :
                        for l in range(cwidth-j-1) :
                            checkerboard[-1-j-l][i] = checkerboard[-2-j-l][i]
                        checkerboard[0][i] = None
    return checkerboard != ckbd

movable = [1, 1, 1, 1]
next_generate_b = []
for k, v in next_generate_order.items() :
    for i in range(v) :
        next_generate_b.append(k)


while 1 :
    showc = "Num2048P - Score: %s" % score
    h_length = 1
    for i in checkerboard :
        for j in i :
            if j is not None :
                h_length = max(h_length, len(str(j)))
    for i in range(cheight) :
        showc += "\n" + v_border
        for j in range(cwidth) :
            if checkerboard[j][i] is None :
                showc += blank_skin * h_length + v_border
            else :
                showc += str(checkerboard[j][i]).center(h_length, blank_skin) + v_border
        showc += "\n" + (cross_border+h_border*h_length) * cwidth + cross_border
    print(showc)
    motions = input("Please input your motion(s):")
    for i in range(len(motions)) :
        if move(motions[i]) :
            movable = [1, 1, 1, 1]
            next_generate = random.choice(next_generate_b)
            while 1 :
                next_generate_a = (random.randint(0, cwidth-1), random.randint(0, cheight-1))
                if checkerboard[next_generate_a[0]][next_generate_a[1]] is None :
                    checkerboard[next_generate_a[0]][next_generate_a[1]] = next_generate
                    break
        else :
            ordinal = str(i+1)
            print("Failed to execute %d%s motion: %s."%(
                i+1,
                "th" if any(ordinal.endswith(x) for x in (
                    "0", "11", "12", "13", "4", "5", "6", "7", "8", "9"
                )) else ("st" if ordinal.endswith("1") else
                         ("nd" if ordinal.endswith("2") else "rd")),
                motions[i]
            ))
            if motions[i].lower() == "w" :
                movable[0] = 0
            elif motions[i].lower() == "s" :
                movable[1] = 0
            elif motions[i].lower() == "a" :
                movable[2] = 0
            elif motions[i].lower() == "d" :
                movable[3] = 0
            if movable == [0, 0, 0, 0] :
                print("Game over! Your score: %s"%score)
                sys.exit(0)
