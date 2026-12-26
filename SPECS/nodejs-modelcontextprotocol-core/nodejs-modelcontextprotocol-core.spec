# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-modelcontextprotocol-core
Version:        2.2.0
Release:        %autorelease
Summary:        Model Context Protocol for TypeScript — public Zod schemas (spec + OAuth/OpenID)
License:        MIT
URL:            https://github.com/modelcontextprotocol/typescript-sdk
VCS:            git:https://github.com/modelcontextprotocol/typescript-sdk.git
#!RemoteAsset:  sha256:818c23bc8e18fd69acd211308009f2dd9b718e4c3b6948c4549989e5af912329
Source0:        https://registry.npmjs.org/@modelcontextprotocol/core/-/core-2.2.0.tgz
Provides:       npm(@modelcontextprotocol/core) = 2.2.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(zod) = 4.6.6
Requires:       npm(zod) = 4.6.6

%description
Model Context Protocol for TypeScript — public Zod schemas (spec + OAuth/OpenID)

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@modelcontextprotocol
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@modelcontextprotocol/core/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@modelcontextprotocol/core/package.json

%files
%{_prefix}/lib/node_modules/@modelcontextprotocol/core

%changelog
%autochangelog
