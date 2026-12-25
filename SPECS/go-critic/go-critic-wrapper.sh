#!/bin/sh
# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

export GOPATH="${GOPATH:-$(go env GOPATH)}:@GOPATH@"
exec @LIBEXECDIR@/go-critic/go-critic "$@"
