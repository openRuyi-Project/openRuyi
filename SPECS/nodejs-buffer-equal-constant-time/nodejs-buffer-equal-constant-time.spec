# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-buffer-equal-constant-time
Version:        1.0.1
Release:        %autorelease
Summary:        Constant-time comparison of Buffers
License:        BSD-3-Clause
URL:            https://github.com/github.com:goinstant/buffer-equal-constant-time
VCS:            git:https://github.com/github.com:goinstant/buffer-equal-constant-time.git
#!RemoteAsset:  sha256:518d36cc22bea6eeb5a27e1f69eafb840174230c128e550ddb022ecf9fbd6f52
Source0:        https://registry.npmjs.org/buffer-equal-constant-time/-/buffer-equal-constant-time-1.0.1.tgz
Provides:       npm(buffer-equal-constant-time) = 1.0.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Constant-time comparison of Buffers

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/buffer-equal-constant-time/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/buffer-equal-constant-time/package.json

%files
%{_prefix}/lib/node_modules/buffer-equal-constant-time

%changelog
%autochangelog
