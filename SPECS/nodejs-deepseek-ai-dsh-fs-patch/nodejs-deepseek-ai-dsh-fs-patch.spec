# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-fs-patch
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Pure Codex-style patch parser and LF text updater with structured match failures
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:58519073ff7c95f58b7ec96641d4edb6fe2c1216f18bc547ed78166929e48dc5
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-fs-patch/-/dsh-fs-patch-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-fs-patch) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Pure Codex-style patch parser and LF text updater with structured match failures

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-fs-patch/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-fs-patch/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-fs-patch

%changelog
%autochangelog
