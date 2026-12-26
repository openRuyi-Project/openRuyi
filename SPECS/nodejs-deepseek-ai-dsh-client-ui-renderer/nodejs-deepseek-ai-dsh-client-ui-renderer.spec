# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-client-ui-renderer
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Browser UI renderer: React slot bindings, ctx.uiRenderer, and the assembled application root
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:d1f57d0702953b853f305bb31fddc3853b9631bc009f46bc80a541a9d290397e
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-client-ui-renderer/-/dsh-client-ui-renderer-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-client-ui-renderer) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Browser UI renderer: React slot bindings, ctx.uiRenderer, and the assembled application root

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-renderer/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-renderer/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-renderer

%changelog
%autochangelog
