# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-range-parser
Version:        1.3.0
Release:        %autorelease
Summary:        Range header field string parser
License:        MIT
URL:            jshttp/range-parser
VCS:            git:jshttp/range-parser.git
#!RemoteAsset:  sha256:36b0aa4b19dbc90bd71b4586077412fc5526c250aa958649615a7aa452a43374
Source0:        https://registry.npmjs.org/range-parser/-/range-parser-1.3.0.tgz
Provides:       npm(range-parser) = 1.3.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Range header field string parser

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/range-parser/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/range-parser/package.json

%files
%{_prefix}/lib/node_modules/range-parser

%changelog
%autochangelog
