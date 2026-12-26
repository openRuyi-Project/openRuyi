# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-minipass
Version:        7.1.3
Release:        %autorelease
Summary:        minimal implementation of a PassThrough stream
License:        BlueOak-1.0.0
URL:            https://github.com/isaacs/minipass
VCS:            git:https://github.com/isaacs/minipass.git
#!RemoteAsset:  sha256:9611fcf7e1ae692a6fa6c3b6f1be4ad80941a3f16e20eccfa66a0c70a3f40556
Source0:        https://registry.npmjs.org/minipass/-/minipass-7.1.3.tgz
Provides:       npm(minipass) = 7.1.3
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
minimal implementation of a PassThrough stream

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/minipass/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/minipass/package.json

%files
%{_prefix}/lib/node_modules/minipass

%changelog
%autochangelog
