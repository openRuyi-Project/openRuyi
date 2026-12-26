# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-modelcontextprotocol-server
Version:        2.2.0
Release:        %autorelease
Summary:        Model Context Protocol implementation for TypeScript - Server package
License:        MIT
URL:            https://github.com/modelcontextprotocol/typescript-sdk
VCS:            git:https://github.com/modelcontextprotocol/typescript-sdk.git
#!RemoteAsset:  sha256:314b5e36210783e4cbd111030617636a5f8f4129aa4cec13a6d154e50167831a
Source0:        https://registry.npmjs.org/@modelcontextprotocol/server/-/server-2.2.0.tgz
Provides:       npm(@modelcontextprotocol/server) = 2.2.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(zod) = 4.6.6
BuildRequires:  npm(@modelcontextprotocol/core) = 2.2.0
Requires:       npm(zod) = 4.6.6
Requires:       npm(@modelcontextprotocol/core) = 2.2.0

%description
Model Context Protocol implementation for TypeScript - Server package

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@modelcontextprotocol
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@modelcontextprotocol/server/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@modelcontextprotocol/server/package.json

%files
%{_prefix}/lib/node_modules/@modelcontextprotocol/server

%changelog
%autochangelog
