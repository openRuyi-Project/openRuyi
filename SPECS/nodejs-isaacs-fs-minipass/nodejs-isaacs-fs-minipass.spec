# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-isaacs-fs-minipass
Version:        4.0.1
Release:        %autorelease
Summary:        fs read and write streams based on minipass
License:        ISC
URL:            https://github.com/npm/fs-minipass
VCS:            git:https://github.com/npm/fs-minipass.git
#!RemoteAsset:  sha256:7cb665085154de3648803675ac7eeb20b0e5dfa6d6920f8c2a4bc731c045f540
Source0:        https://registry.npmjs.org/@isaacs/fs-minipass/-/fs-minipass-4.0.1.tgz
Provides:       npm(@isaacs/fs-minipass) = 4.0.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(minipass) = 7.1.3
Requires:       npm(minipass) = 7.1.3

%description
fs read and write streams based on minipass

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@isaacs
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@isaacs/fs-minipass/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@isaacs/fs-minipass/package.json

%files
%{_prefix}/lib/node_modules/@isaacs/fs-minipass

%changelog
%autochangelog
