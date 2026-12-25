#!/bin/sh
# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-License-Identifier: MulanPSL-2.0

# Use packaged command sources by default; callers can select their own Go mode.
export GO111MODULE="${GO111MODULE:-off}"
export GOPATH="${GOPATH:-@GOPATH@}"
export GOTOOLCHAIN="${GOTOOLCHAIN:-local}"
# Trimmed Go binaries may not embed GOROOT; ask the selected system compiler.
if [ -z "${GOROOT:-}" ]; then
    GOROOT=$(go env GOROOT) || exit
    export GOROOT
fi
exec @LIBEXECDIR@/u-root "$@"
